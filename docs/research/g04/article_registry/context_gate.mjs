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

export {build};
