// Research-only deterministic occurrence routing; never grants CEFR admission.
function build(materials,policy){
 const lists=Object.fromEntries(Object.entries(policy.form_lists).map(([k,v])=>[k,new Set(v)]));
 const meta=new Set(policy.meta_words);
 const fields=materials.flatMap(z=>[{id:z.id+":R",set:z.id,kind:"reading",role:"LEARNER_INPUT",text:z.reading},{id:z.id+":L",set:z.id,kind:"listening",role:"LEARNER_INPUT_SCRIPT",text:z.listening},{id:z.id+":SC",set:z.id,kind:"speaking_context",role:"MIXED_ROLE_CARD",text:z.speaking_context},{id:z.id+":WC",set:z.id,kind:"writing_context",role:"MIXED_ROLE_CARD",text:z.writing_context},...z.tasks.flatMap(t=>[{id:t.id+":P",set:z.id,kind:"prompt",role:["R","L"].includes(t.skill)?"RECEPTIVE_QUESTION_MIXED":"OPERATION_AND_EMBEDDED_TARGET",text:t.prompt},{id:t.id+":A",set:z.id,kind:"answer",role:["R","L"].includes(t.skill)?"REFERENCE_NOT_PREEXPOSED":"PRODUCTION_MODEL_NOT_PREEXPOSED",text:t.answer},...(t.negative_answers||[]).map((v,i)=>({id:t.id+":N"+i,set:z.id,kind:"negative",role:"VALIDATION_DISTRACTOR_VISIBILITY_UNKNOWN",text:v}))])]);
 const occ=[],tot={},formSet=new Set(),perSet={};
 const add=(m,k)=>m[k]=(m[k]||0)+1;
 for(const f of fields){
  const lower=f.text.toLowerCase(), spans=[];
  for(const r of policy.chunk_rules)if(r.sets.includes(f.set)){let re=new RegExp("(^|[^a-z'])("+r.phrase+")(?=$|[^a-z'])","gi");for(const m of lower.matchAll(re))spans.push({from:m.index+m[1].length,to:m.index+m[1].length+m[2].length,r});}
  for(const m of f.text.matchAll(/[a-z]+(?:'[a-z]+)?/gi)){
   const w=m[0].toLowerCase(),pos=m.index;
   const candidate=lists.NAME.has(w)?"NAME":lists.NO_A1.has(w)?"NO_A1":lists.UNMATCHED.has(w)?"UNMATCHED":"A1_OPTION";
   formSet.add(w);let route="A1_OPTION_CONTEXT_PENDING",ev=null,gloss=null;
   const span=spans.find(s=>pos>=s.from&&pos<s.to);
   const r=policy.support_rules.find(r=>r.sets.includes(f.set)&&r.surfaces.includes(w));
   if((f.kind==="listening"||f.kind==="answer")&&/^\s*:/.test(f.text.slice(pos+m[0].length))){route="SPEAKER_LABEL_METADATA";}
   else if(candidate==="NAME"||(w==="may"&&m[0]==="May"&&f.set==="AR04-M01")){route="PROPER_NAME_CANDIDATE";}
   else if(span){route=span.r.status==="AUTHOR_CONTEXT_MATCH"?(span.r.level==="A1"?"A1_CHUNK_AUTHOR_MATCH":"SUPPORT_CHUNK_AUTHOR_MATCH"):"SUPPORT_CHUNK_CONTEXT_PENDING";ev=span.r.id;gloss=span.r.zh;}
   else if(w==="can"&&/^can\s+i\s+(use|open|draw)\b/i.test(f.text.slice(pos))){route="PREVIEW_PERMISSION_A2";ev=10880;}
   else if(w==="can"&&/^can\s+(you|i\s+have)\b/i.test(f.text.slice(pos))){route="A1_SENSE_AUTHOR_MATCH";ev=10827;}
   else if(w==="put"&&/^put\s+(?:it|a book|the pencil|a spoon)\s+(?:on|in|down)\b/i.test(f.text.slice(pos))){route="A1_CHUNK_AUTHOR_MATCH";ev="SAFE_CHUNK_002450";}
   else if(w==="put"){route="CHUNK_BOUNDARY_REVIEW";ev="SAFE_CHUNK_002450";gloss="放置";}
   else if(r){route=r.status==="AUTHOR_CONTEXT_MATCH"?"SUPPORT_WORD_AUTHOR_MATCH":"SUPPORT_WORD_CONTEXT_PENDING";ev=r.row;gloss=r.zh;}
   else if(w==="glass"&&["AR02-M01","AR02-M02"].includes(f.set)){route="A1_SENSE_AUTHOR_MATCH";ev=3666;}
   else if(w==="address"&&f.set==="AR03-M03"){route="A1_SENSE_AUTHOR_MATCH";ev=437;}
   else if(w==="please"){route="A1_SENSE_AUTHOR_MATCH";ev=11119;}
   else if(["wash","washes","washing"].includes(w)&&f.set==="AR03-M01"){route="A1_SENSE_AUTHOR_MATCH";ev=9920;}
   else if(["before","after"].includes(w)&&f.set==="AR03-M01"&&/^(before (lunch|breakfast)|after a visit)\b/i.test(f.text.slice(pos))){route="A1_SENSE_AUTHOR_MATCH";ev=w==="before"?10902:10886;}
   else if(["prompt","speaking_context","writing_context"].includes(f.kind)&&meta.has(w)){route="OPERATION_CANDIDATE_REVIEW";}
   else if(candidate==="NO_A1"){route="NON_A1_OPTION_REVIEW";}
   else if(candidate==="UNMATCHED"){route="NO_COMPLETE_LEXICAL_MATCH";}
   // Neither a source candidate nor an author-selected context is independent proof.
   occ.push([f.id,pos,m[0],candidate,route,ev,gloss]);
   add(tot,route);perSet[f.set]??={};add(perSet[f.set],route);
  }
 }
 const field_counts={};for(const f of fields){field_counts[f.role]??={fields:0,tokens:0};field_counts[f.role].fields++;field_counts[f.role].tokens+=occ.filter(o=>o[0]===f.id).length}
 return {fields,occurrences:occ,occurrence_columns:["field_id","start_char_offset","surface","prior_form_candidate_status","route","evp_row_or_safe_chunk_id","support_gloss_zh"],totals:tot,per_set:perSet,field_counts,forms:[...formSet].sort(),canonical_admission:false,full_lexical_gate:false,full_chunks_gate:false};
}


function reviewResidual(e,materials,rules){
 const fidx=new Map(e.fields.map(f=>[f.id,f])),pending=new Set(rules.baseline_pending),changes=[],counts={},byRole={},statusByIndex=[],itemResults=[];
 const add=(o,k)=>o[k]=(o[k]||0)+1;
 const allowed=f=>["reading","listening","answer"].includes(f.kind)||f.role==="RECEPTIVE_QUESTION_MIXED";
 const modes={
 drawing_verb:(w,pre,post)=>w!=="drawing"||/\b(?:am|is|are|'m|'s|'re)\s*$/i.test(pre)||/\b(?:i'm|he's|she's)\s*$/i.test(pre),
 look_at:(w,pre,post)=>/^look(?:ing)? at\b/i.test(post),
 look_for:(w,pre,post)=>/^looking for\b/i.test(post),
 help_verb:(w,pre,post)=>!/\b(?:for|request|without)\s*$/i.test(pre)&&!/^help\b[.!?]/i.test(post),
 in_place:(w,pre,post)=>/^in (?:a |the |your |my |his |her )?(?:classroom|class|school hall|glass|cup|box|bag|kitchen)\b/i.test(post),
 on_surface:(w,pre,post)=>/^on (?:a |the |my |his |her )?(?:table|floor|desk|wall|plan)\b/i.test(post),
 at_place:(w,pre,post)=>/^at (?:an |the )?(?:animal park|home|art table)\b/i.test(post),
 have_possession:(w,pre,post)=>!/\bcan i\s*$/i.test(pre)&&/^(?:has|have) (?:a |an |two |some |one )/i.test(post),
 do_aux:(w,pre,post)=>/^(?:do|does) (?:you|they|he|she|it|kim|jo|mia|ben|tom|ella|eva|the giraffe|giraffes|not)\b/i.test(post),
 do_action:(w,pre,post)=>w==="doing"&&/\b(?:are|is)\b[^.!?]*$/i.test(pre),
 not_aux:(w,pre,post)=>/\b(?:am|is|are|do|does|can)\s*$/i.test(pre),
 every_time:(w,pre,post)=>/^every (?:day|morning|friday)\b/i.test(post),
 no_answer:(w,pre,post)=>/^no[,.!]/i.test(post)
 };
 const chunkSpan=new Map(); for(const f of e.fields){if(!allowed(f))continue;const matches=[...f.text.matchAll(new RegExp(rules.chunk.pattern,"gi"))];chunkSpan.set(f.id,matches.map(m=>[m.index,m.index+m[0].length]))}
 const scope=(r,f)=>!r.set||r.set.split(" ").includes(f.set);
 for(const [i,o] of e.occurrences.entries()){
  let f=fidx.get(o[0]),w=o[2].toLowerCase(),old=o[4],pre=f.text.slice(0,o[1]),post=f.text.slice(o[1]),decision=null;
  if(allowed(f)&&pending.has(old)){
   const s=rules.special.find(r=>r.forms.includes(w)&&scope(r,f)&&(!r.mode||modes[r.mode](w,pre,post)));
   const chunk=chunkSpan.get(f.id)?.find(([a,b])=>o[1]>=a&&o[1]<b);
   const g=rules.groups.find(r=>r.forms.includes(w));
   // Only lexical targets in chunk span, not all surrounding words. Do not overwrite prior admitted metadata.
   if(chunk&&["take","takes","taking","a","photo","picture"].includes(w))decision={route:"A1_CHUNK_CONTEXT_AUTHOR_REVIEW",ref:rules.chunk.id,level:"A1",reason:rules.chunk.sense};
   else if(s)decision={route:s.level==="A1"?"A1_SENSE_CONTEXT_AUTHOR_REVIEW":"NON_A1_SUPPORT_CONTEXT_AUTHOR_REVIEW",ref:s.row,level:s.level,reason:s.reason,gloss:s.zh||null};
   else if(g){
    // Avoid applying colour adjective to standalone blue/red/green noun; picture/book nouns etc. are reviewed in the bounded text.
    const col=["blue","red","green","yellow"].includes(w);
    if(!col||new RegExp("^"+w+"\\s+(?:cup|pencil|book|one)\\b","i").test(post)||/\b(?:is|are)\s*$/i.test(pre))
    decision={route:"A1_SENSE_CONTEXT_AUTHOR_REVIEW",ref:g.row,level:g.level,reason:g.lemma+" / "+g.sense};
   }
  }
  const route=decision?.route||old;
  if(decision)changes.push({occurrence_index:i,field_id:o[0],offset:o[1],surface:o[2],prior_route:old,...decision});
  statusByIndex.push(route);add(counts,route);byRole[f.role]??={total:0,pending_before:0,pending_after:0,reviewed_this_round:0};let b=byRole[f.role];b.total++;if(pending.has(old))b.pending_before++;if(pending.has(route))b.pending_after++;if(decision)b.reviewed_this_round++;
 }
 // Each item keeps evidence boundary: receptive input passage and prompt; productive model and role card are candidate evidence,
 // not actual required student lexicon or a proof of independent competence.
 const byField=new Map();for(let i=0;i<e.occurrences.length;i++){let id=e.occurrences[i][0];if(!byField.has(id))byField.set(id,[]);byField.get(id).push(i)}
 for(const z of materials)for(const t of z.tasks){
  const input=t.skill==="R"?z.id+":R":t.skill==="L"?z.id+":L":t.skill==="S"?z.id+":SC":z.id+":WC";
  const indices=[...new Set([input,t.id+":P",t.id+":A"].flatMap(id=>byField.get(id)||[]))];
  const nonA1=indices.filter(i=>/SUPPORT_WORD|SUPPORT_CHUNK|NON_A1_SUPPORT|PREVIEW_PERMISSION/.test(statusByIndex[i]));
  const unresolved=indices.filter(i=>pending.has(statusByIndex[i]));
  const modelNonA1=nonA1.filter(i=>e.occurrences[i][0]===t.id+":A");
  itemResults.push({item_id:t.id,skill:t.skill,input_field:input,question_field:t.id+":P",reference_field:t.id+":A",receptive_or_productive:["R","L"].includes(t.skill)?"RECEPTIVE":"PRODUCTIVE_OR_INTERACTIVE",input_or_model_support_candidates:[...new Set(nonA1.map(i=>e.occurrences[i][2].toLowerCase()))].sort(),model_support_candidates:[...new Set(modelNonA1.map(i=>e.occurrences[i][2].toLowerCase()))].sort(),unresolved_occurrence_count:unresolved.length,review_status:nonA1.length?"SUPPORT_BOUNDARY_REVIEW":"CONTEXT_OR_SEQUENCE_REVIEW",independent_A1_assessment_eligible:false,reason:"Author candidate review only; contextual, sequence, support-dependency and independent validation gates remain open. Model vocabulary is not assumed mandatory for all valid responses."});
 }
 return {changes,counts,by_role:byRole,item_results:itemResults,pending_before:e.occurrences.filter(o=>pending.has(o[4])).length,pending_after:statusByIndex.filter(s=>pending.has(s)).length};
}


function reviewClosure(e,r3,rules){
 const prior=new Map(r3.changes.map(c=>[c.occurrence_index,c])),fidx=new Map(e.fields.map(f=>[f.id,f])),pend=new Set(rules.pending_routes),exact=new Map(rules.exact_occurrence_decisions.map(x=>[x.i,x])),nodes=new Set(rules.grammar_nodes.map(x=>x.id)),changes=[],statuses=[],counts={},byRole={};
 const add=(m,k)=>m[k]=(m[k]||0)+1;
 const eligible=f=>["reading","listening","answer"].includes(f.kind)||f.role==="RECEPTIVE_QUESTION_MIXED";
 const lex=(row,note)=>{let a=rules.source_rows[row];if(!a)throw Error("missing row "+row);return{route:a.level==="A1"?"R4_LEXICAL_CONTEXT_CANDIDATE":"R4_SUPPORT_CONTEXT_CANDIDATE",reference:row,level:a.level,note:note||a.guideword,authority:"EVP_SELECTED_CONTEXT"}};
 const gram=(id,note)=>{id="G03-"+id;if(!nodes.has(id))throw Error("unknown grammar "+id);return{route:"R4_GRAMMAR_FORM_CONTEXT_CANDIDATE",reference:id,level:null,note,authority:"G04_RESEARCH_NODE_NOT_LEXICAL_CEFR"}};
 const chunk=(id,note)=>{let a=rules.chunk_refs[id];if(!a)throw Error("unknown chunk");return{route:a.level==="A1"?"R4_CHUNK_CONTEXT_CANDIDATE":"R4_SUPPORT_CONTEXT_CANDIDATE",reference:id,level:a.level,note,authority:"SAFE_CHUNK_RESEARCH"}};
 const map={his:10988,their:11184,they:11208,them:11204,we:11292,some:11168,friday:4179,dad:1719,"dad's":1719,mum:4916,day:2504};
 for(const [i,o] of e.occurrences.entries()){
  let f=fidx.get(o[0]),w=o[2].toLowerCase(),old=prior.get(i)?.route||o[4],pre=f.text.slice(0,o[1]),post=f.text.slice(o[1]),q=pre.slice(Math.max(pre.lastIndexOf("."),pre.lastIndexOf("?"),pre.lastIndexOf("!"),pre.lastIndexOf(":"))+1),dec=null;
  if(eligible(f)&&pend.has(old)){
   if(exact.has(i)){let x=exact.get(i);if(o[2]!==x.surface)throw Error("concordance drift "+i);if(x.ref!=null)dec=typeof x.ref==="string"?chunk(x.ref,x.note):lex(x.ref,x.note);}
   else if(w==="the"&&/^the same\b/i.test(post))dec=chunk("SAFE_CHUNK_002946","Same items across days; no lexical-level transfer from unrelated uses.");
   else if(w==="the"&&!/^the (start|end|first)\b/i.test(post))dec=lex(11177,"Specific object/person/place in bounded sentence, not superlative.");
   else if(w==="a")dec=lex(10862,"Indefinite NP; surrounding phrase can still exceed A1.");
   else if(w==="an")dec=lex(10875,"Indefinite article before vowel sound.");
   else if(w==="and")dec=lex(/\bplease\b/i.test(q)||/^(?:put|read)\b/i.test(q.trim())?8:7,"Coordinated people/objects or actions; instruction order separate.");
   else if(w==="it")dec=lex(11097,"Refers to previously introduced animal/object; existential there is distinct.");
   else if(w==="her")dec=lex(10987,"Possessive determiner in bounded text; recipient her is explicit exception.");
   else if(w==="this")dec=lex(11240,"Previously introduced email.");
   else if(map[w])dec=lex(map[w],"Bounded referent or time noun.");
   else if(w==="what")dec=lex(/^what (?:two|colour|kind|number)\b/i.test(post)?11244:11294,"Question form; embedded construction checked separately.");
   else if(w==="which")dec=lex(11247,"Question determiner before noun.");
   else if(w==="when")dec=lex(10784,"Direct question asking time.");
   else if(["am","is","are","i'm","he's","it's","isn't"].includes(w)){
    if(/\bthere\s*$/i.test(pre))dec=gram(w==="are"?"F07F08-THERE_PL":"F07F08-THERE_SG","Existential finite BE; not EVP PLACE sense.");
    else if(w==="isn't")dec=gram("F01F02-BE_NEG","Negative finite BE short response; independent level not inferred.");
    else dec=gram("F01F02-BE_AGREE","Finite BE form in source text. This is an agreement-form candidate only; copula vs progressive vs question not collapsed. EVP lexical and auxiliary senses remain distinct.");
   }
   else if(w==="there"&&/^there (?:is|are)\b/i.test(post))dec=gram(/^there are\b/i.test(post)?"F07F08-THERE_PL":"F07F08-THERE_SG","Existential introduction, not locative adverb.");
   else if(["do","does","don't","doesn't"].includes(w)){
    if(/^(?:don't|doesn't)\b/i.test(post)&&!/[?]/.test(q))dec=gram("F01F02-PS_NEG","Negative contracted auxiliary or elliptical reply; not lexical action.");
    else if(/^(?:do|does)\s+not\b/i.test(post))dec=gram("F01F02-PS_NEG","Explicit negative auxiliary.");
    else if(/^(?:do|does)\s*(?:[.!?]|$)/i.test(post))dec=gram("F01F02-PS_YN","Elliptical short-answer form. EVP AVOID REPEATING row 10946 B1 not used to infer whole construction CEFR.");
    else if(/^(?:do|does)\s+(?:[A-Za-z]+)\b/i.test(post))dec=gram("F01F02-PS_YN","Question auxiliary; full interrogative subtype not asserted.");
   }
   else if(w==="writing")dec=lex(10346,"Producing written marks/number, not a noun or written genre.");
   else if(w==="have"&&/\bcan i\s*$/i.test(pre))dec=gram("F07F08-CAN_HAVE","Requesting an object, not permission or simple possession.");
   else if(w==="in"&&/^in (?:their|the) photo\b/i.test(post))dec=null;
  }
  if(dec)changes.push({i,field_id:o[0],offset:o[1],surface:o[2],prior_route:old,...dec});
  let status=dec?.route||old;statuses.push(status);add(counts,status);
  byRole[f.role]??={total:0,pending_before:0,pending_after:0,review_delta:0};let b=byRole[f.role];b.total++;if(pend.has(old))b.pending_before++;if(pend.has(status))b.pending_after++;if(dec)b.review_delta++;
 }
 const presentation=rules.translations.map(x=>{let f=fidx.get(x.field_id);if(!f)throw Error("overlay field missing");const indices=e.occurrences.flatMap((o,i)=>o[0]===x.field_id?[i]:[]);return{field_id:x.field_id,original_text:f.text,role:x.role,zh_candidate:x.zh,revision_pending:!!x.revision_pending,source_occurrences:indices.length,pending_source_occurrences:indices.filter(i=>pend.has(statuses[i])).length,embedded_english_requires_separate_review:/[A-Za-z]/.test(x.zh),status:"DELIVERY_CANDIDATE_NOT_APPLIED_NOT_LEXICALLY_ADMITTED"}});
 return{changes,counts,by_role:byRole,presentation,assessment_counts:rules.item_review.reduce((a,x)=>(add(a,x.classification),a),{}),pending_before:statuses.filter((_,i)=>pend.has(prior.get(i)?.route||e.occurrences[i][4])).length,pending_after:statuses.filter(s=>pend.has(s)).length,unresolved_occurrence_indices:statuses.flatMap((s,i)=>pend.has(s)?[i]:[])};
}


function applyResearchRevisions(materials,revisions){
 const cloned=JSON.parse(JSON.stringify(materials)),rev=new Map(revisions.map(x=>[x.id,x]));
 if(rev.size!==revisions.length)throw Error("duplicate revision");
 const applied=[];
 for(const z of cloned)for(let i=0;i<z.tasks.length;i++){
  const t=z.tasks[i],r=rev.get(t.id);if(!r)continue;
  if(JSON.stringify(t)!==JSON.stringify(r.original)||t.skill!=="S")throw Error("original revision mismatch "+t.id);
  const n={...t,prompt:r.prompt,answer:r.answer,knowledge_ids:r.knowledge_ids,revision_id:t.id+"-"+r.version,research_item_role_card:r.role_card,research_item_role_card_zh:r.role_card_zh,research_scoring_rubric:r.rubric,canonical_admission:false,research_only:true,runtime_enabled:false};
  if("knowledge_scope" in n)n.knowledge_scope=r.knowledge_ids;
  if("evidence_or_rubric" in n)n.evidence_or_rubric=r.rubric;
  if("evidence" in n)n.evidence=[r.rubric];
  if("negative_answers" in n)n.negative_answers=[];
  z.tasks[i]=n;applied.push(n.id);
 }
 if(applied.length!==revisions.length)throw Error("missing revision");
 return {materials:cloned,applied};
}

export {build,reviewResidual,reviewClosure,applyResearchRevisions};
