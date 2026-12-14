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

export {build,reviewResidual};
