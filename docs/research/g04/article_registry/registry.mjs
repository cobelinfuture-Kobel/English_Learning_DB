function canonical(url){
 const m=/^(https?):\/\/([a-z0-9.-]+)(?::(80|443))?(\/[^?#]*)?(\?[^#]*)?(?:#.*)?$/i.exec(url);
 if(!m)throw Error("INVALID_URL");const p=m[1].toLowerCase();
 if(m[3]&&!((p==="http"&&m[3]==="80")||(p==="https"&&m[3]==="443")))throw Error("INVALID_PORT");
 const q=(m[5]||"").slice(1).split("&").filter(x=>x&&!/^(utm_[^=]*|fbclid|gclid)=/i.test(x)).join("&");
 return p+"://"+m[2].toLowerCase()+(m[4]||"/")+(q?"?"+q:"");
}

function empty(){return {schema_version:1,articles:[],events:[],materials:[]};}

function apply(state,input){
 const n=JSON.parse(JSON.stringify(state)),a=JSON.parse(JSON.stringify(input));
 const req=(v,m)=>{if(!v)throw Error(m);};
 req(n.schema_version===1&&a.id&&a.batch&&a.at&&a.mode,"INVALID_EVENT");
 const old=n.events.find(e=>e.input.id===a.id);
 if(old){req(JSON.stringify(old.input)===JSON.stringify(a),"EVENT_ID_CONFLICT");return n;}
 let result,article_id=null;
 if(a.mode==="DISCOVERY"){
  const c=a.candidate;req(c&&c.source_id&&c.publisher&&c.title&&c.url,"METADATA_REQUIRED");
  const url=canonical(c.url);req(!c.raw_text&&!c.full_text,"RAW_TEXT_PROHIBITED");
  if(c.content_hash!=null)req(/^[a-f0-9]{64}$/.test(c.content_hash)&&c.hash_basis==="AUTHORIZED_ORIGINAL_BYTES","HASH_BASIS_REQUIRED");
  const available=c.status==="EXTRACTED_NOTES";
  if(available)req(c.work_key&&c.version_key&&c.identity_review&&["FACT_NOTES_ONLY","PUBLIC_DOMAIN_PLOT_ONLY"].includes(c.rights)&&c.rights_basis&&Array.isArray(c.notes)&&c.notes.length&&c.notes.every(x=>typeof x==="string"&&x.trim()),"ADMISSION_REQUIRED");
  const matches=n.articles.filter(x=>(c.work_key&&x.work_key===c.work_key)||x.versions.some(v=>v.canonical_url===url||(c.content_hash&&v.content_hash===c.content_hash)||(c.native_id&&v.source_id===c.source_id&&v.native_id===c.native_id)));
  const meta={source_id:c.source_id,publisher:c.publisher,title:c.title,original_url:c.url,canonical_url:url,version_key:c.version_key||null,native_id:c.native_id||null,content_hash:c.content_hash||null,publication_date:c.publication_date||null,identity_review:c.identity_review||null,first_seen:a.at};
  if(matches.length>1||c.identity_status==="UNCERTAIN")result="HOLD_IDENTITY_REVIEW";
  else if(matches.length===1){
   const x=matches[0];article_id=x.article_id;
   if(c.work_key&&c.work_key!==x.work_key)result="HOLD_IDENTITY_CONFLICT";
   else{
    const v=x.versions.find(v=>v.version_key===c.version_key);
    if(v&&c.content_hash&&v.content_hash&&v.content_hash!==c.content_hash)result="HOLD_VERSION_CHANGE";
    else if(v&&v.canonical_url!==url)result="HOLD_VERSION_KEY_CONFLICT";
    else{
     if(!v&&!x.versions.some(v=>v.canonical_url===url)&&c.version_key)x.versions.push({...meta,status:"ALIAS_ONLY",rights:null,rights_basis:null,notes:null});
     result="SKIPPED_ALREADY_EXTRACTED";
    }
   }
  }else if(!available){result=c.status||"PENDING";}
  else if(n.articles.some(x=>x.title.toLowerCase()===c.title.toLowerCase())&&!c.distinct_work_evidence)result="HOLD_TITLE_COLLISION";
  else{
   article_id="ART-"+String(n.articles.length+1).padStart(6,"0");
   n.articles.push({article_id,work_key:c.work_key,publisher:c.publisher,title:c.title,topic:c.topic||null,scene:c.scene||null,parent_work_id:c.parent_work_id||null,extracted_at:a.at,first_batch:a.batch,status:"EXTRACTED_NOTES",versions:[{...meta,status:"EXTRACTED_NOTES",rights:c.rights,rights_basis:c.rights_basis,notes:c.notes}]});
   result="NEW_ARTICLE";
  }
 }else if(a.mode==="INTERNAL_ADAPTATION"){
  const x=n.articles.find(x=>x.article_id===a.article_id);req(x,"UNKNOWN_ARTICLE");
  const v=x.versions.find(v=>v.version_key===a.version_key);req(v&&v.status==="EXTRACTED_NOTES"&&["FACT_NOTES_ONLY","PUBLIC_DOMAIN_PLOT_ONLY"].includes(v.rights),"RIGHTS_OR_VERSION_BLOCKED");
  req(a.material_id&&a.model&&Array.isArray(a.knowledge_ids)&&a.knowledge_ids.length&&Array.isArray(a.item_ids)&&a.item_ids.length&&new Set(a.item_ids).size===a.item_ids.length,"MATERIAL_LINEAGE_REQUIRED");
  req(!n.materials.some(m=>m.material_id===a.material_id||m.item_ids.some(i=>a.item_ids.includes(i))),"MATERIAL_OR_ITEM_DUPLICATE");
  article_id=x.article_id;n.materials.push({material_id:a.material_id,article_id,version_key:a.version_key,knowledge_ids:a.knowledge_ids,item_ids:a.item_ids,model:a.model,rights:v.rights,created_at:a.at,batch:a.batch,research_only:true,canonical_admission:false});result="ADAPTATION_RECORDED";
 }else if(a.mode==="AUDIT"){
  const m=n.materials.find(m=>m.material_id===a.material_id);req(m&&a.audit_status&&a.audit_note,"AUDIT_LINEAGE_REQUIRED");article_id=m.article_id;result="AUDIT_RECORDED";
 }else throw Error("UNKNOWN_MODE");
 n.events.push({input:a,result,article_id});return n;
}

function replay(events){let s=empty();for(const e of events){s=apply(s,e.input);if(JSON.stringify(s.events.at(-1))!==JSON.stringify(e))throw Error("REPLAY_MISMATCH");}return s;}

function stats(s,batch){
 const e=s.events.filter(x=>!batch||x.input.batch===batch),a=e.filter(x=>x.result==="ADAPTATION_RECORDED");
 return {cumulative_unique_articles:s.articles.length,new_articles:e.filter(x=>x.result==="NEW_ARTICLE").length,duplicates_skipped:e.filter(x=>x.result==="SKIPPED_ALREADY_EXTRACTED").length,blocked_or_pending:e.filter(x=>!["NEW_ARTICLE","SKIPPED_ALREADY_EXTRACTED","ADAPTATION_RECORDED","AUDIT_RECORDED"].includes(x.result)).length,internal_adaptations:a.length,unique_reused_articles:new Set(a.map(x=>x.article_id)).size,generated_items:a.reduce((v,x)=>v+x.input.item_ids.length,0),audit_events:e.filter(x=>x.result==="AUDIT_RECORDED").length};
}

function selftest(){
 const t=[];const ck=(n,v)=>{if(!v)throw Error("FAIL "+n);t.push(n);};const rejects=f=>{try{f();return false;}catch{return true;}};
 const c={source_id:"TEST",publisher:"Test",title:"A",url:"https://example.com/a?utm_source=x",work_key:"a",version_key:"v1",status:"EXTRACTED_NOTES",rights:"FACT_NOTES_ONLY",rights_basis:"fixture",notes:["fixture"],identity_review:"fixture",content_hash:null};
 const e=(id,candidate,batch="T1")=>({id,batch,at:"2026-12-14",mode:"DISCOVERY",candidate});
 let s=apply(empty(),e("1",c));s=JSON.parse(JSON.stringify(s));ck("first extraction",s.articles.length===1);
 s=apply(s,e("2",{...c,url:"https://EXAMPLE.com/a?utm_source=y#part"},"T2"));ck("cross-batch URL",s.events.at(-1).result==="SKIPPED_ALREADY_EXTRACTED"&&s.articles.length===1);
 s=apply(s,e("3",{...c,url:"https://example.org/a",version_key:"v2",identity_review:"reviewed republication",status:"ALIAS_ONLY",notes:null},"T2"));ck("cross-site alias",s.articles[0].versions.length===2&&s.articles.length===1);
 s=apply(s,e("4",{...c,url:"https://example.com/a?rl=100",version_key:"v3",status:"ALIAS_ONLY",notes:null}));ck("meaningful query retained",s.articles[0].versions.length===3);
 s=apply(s,e("5",{...c,url:"https://example.com/b",work_key:"b"}));ck("same title hold",s.events.at(-1).result==="HOLD_TITLE_COLLISION");
 s=apply(s,e("6",{...c,url:"https://example.com/b",work_key:"b",distinct_work_evidence:"different author"}));ck("distinct same title",s.articles.length===2);
 s=apply(s,e("7",{...c,url:"https://example.com/c",work_key:"c",status:"BLOCKED_RIGHTS"}));ck("blocked not counted",s.articles.length===2);
 s=apply(s,e("8",{...c,title:"C",url:"https://example.com/c",work_key:"c"}));ck("successful retry",s.articles.length===3);
 s=apply(s,e("9",{...c,url:"https://example.com/d",work_key:"d",identity_status:"UNCERTAIN"}));ck("uncertain hold",s.events.at(-1).result==="HOLD_IDENTITY_REVIEW");
 ck("bad rights",rejects(()=>apply(s,e("10",{...c,rights:"UNKNOWN"}))));
 ck("raw text",rejects(()=>apply(s,e("11",{...c,raw_text:"x"}))));
 ck("hash without evidence",rejects(()=>apply(s,e("12",{...c,content_hash:"a".repeat(64)}))));
 const a={id:"13",batch:"T3",at:"2026-12-14",mode:"INTERNAL_ADAPTATION",article_id:"ART-000001",version_key:"v1",material_id:"M1",knowledge_ids:["K"],item_ids:["I1"],model:"fixture"};
 s=apply(s,a);ck("reuse no new article",s.articles.length===3&&stats(s,"T3").generated_items===1);
 ck("idempotent event",JSON.stringify(apply(s,a))===JSON.stringify(s));
 ck("event conflict",rejects(()=>apply(s,{...a,material_id:"other"})));
 ck("unknown article",rejects(()=>apply(s,{...a,id:"14",article_id:"missing"})));
 ck("item collision",rejects(()=>apply(s,{...a,id:"15",material_id:"M2"})));
 ck("alias cannot adapt",rejects(()=>apply(s,{...a,id:"15a",material_id:"M2",item_ids:["I2"],version_key:"v2"})));
 s=apply(s,{id:"16",batch:"T3",at:"2026-12-14",mode:"AUDIT",material_id:"M1",audit_status:"MODEL_ONLY",audit_note:"test"});
 ck("append-only replay",JSON.stringify(replay(JSON.parse(JSON.stringify(s.events))))===JSON.stringify(s));
 const hc={...c,title:"H",url:"https://example.com/h",work_key:"hash",content_hash:"b".repeat(64),hash_basis:"AUTHORIZED_ORIGINAL_BYTES"};
 s=apply(s,e("17",hc));s=apply(s,e("18",{...hc,url:"https://example.net/h",version_key:"v2",status:"ALIAS_ONLY",notes:null}));ck("exact hash alias",s.events.at(-1).result==="SKIPPED_ALREADY_EXTRACTED");
 s=apply(s,e("19",{...hc,content_hash:"c".repeat(64)}));ck("version change hold",s.events.at(-1).result==="HOLD_VERSION_CHANGE");
 ck("historical event count survives",s.events.length===14);
 return t;
}

export {canonical,empty,apply,replay,stats,selftest};
