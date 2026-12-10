/* R04 bounded offline research prototype. No model calls or learner authority writes. */
function createPilot(manifest, now=()=>new Date().toISOString()) {
  const tasks=Object.fromEntries(manifest.tasks.map(t=>[t.id,t]));
  const main=manifest.tasks.filter(t=>t.phase!=='reassessment').map(t=>t.id);
  const state={schema:'V2-R04-EVIDENCE-1',pilot_id:manifest.pilot_id,session_started:now(),mode:'TEXT_ONLY',evidence_type:'UNVERIFIED_LOCAL_SESSION',index:0,taskId:main[0],stage:'NONE',attempts:[],completed:false,priorExposure:'UNKNOWN',assistedMain:[],reviewRequired:[],source_sha256:manifest.source_sha256};
  const clean=x=>x.trim().toLowerCase().replace(/[’]/g,"'").replace(/[.!?]+$/,'').replace(/\s+/g,' ');
  function score(t,answer){
    const a=clean(answer), np=[t.adj,t.noun].filter(Boolean).join(' '), article=t.article;
    const out=(meaning,form,category)=>({meaning,form,category,pass:meaning==='PASS'&&form==='PASS'});
    if(!a)return out('UNKNOWN','UNKNOWN','EMPTY');
    // Exact bounded variants, no substrings accepted as complete response.
    if(t.kind==='phrase'){
      if(a===`${article} ${np}`)return out('PASS','PASS','TARGET_MET');
      if(a===np||['a','an','the'].some(x=>a===`${x} ${np}`))return out('PASS','FAIL','ARTICLE_SELECTION');
      if(/^(a|an|the)?\s*(old |small |red )?(book|bag|pen|apple|box)$/.test(a))return out('FAIL','UNKNOWN','MEANING_OR_LEXICAL_REVIEW');
      return out('UNKNOWN','UNKNOWN','MANUAL_REVIEW');
    }
    if(t.kind==='clause'){
      const prefixes=['i can see','i see'];
      for(const prefix of prefixes){
        if(a===`${prefix} ${article} ${np}`)return out('PASS','PASS','TARGET_MET');
        if(a===`${prefix} ${np}`||['a','an','the'].some(x=>a===`${prefix} ${x} ${np}`))return out('PASS','FAIL','ARTICLE_SELECTION');
      }
      if(a===`${article} ${np}`||a===np)return out('PASS','FAIL','CLAUSE_INCOMPLETE');
      if(/^(i can see|i see) (a |an |the )?(old |small |red )?(book|bag|pen|apple|box)$/.test(a))return out('FAIL','UNKNOWN','MEANING_OR_LEXICAL_REVIEW');
      return out('UNKNOWN','UNKNOWN','MANUAL_REVIEW');
    }
    if(t.kind==='location'){
      const subjects=[`the ${t.noun}`,'it']; const loc=`the ${t.container}`;
      if(subjects.some(s=>a===`${s} is in ${loc}`))return out('PASS','PASS','TARGET_MET');
      if(a===`in ${loc}`||subjects.some(s=>a===`${s} in ${loc}`))return out('PASS','FAIL','CLAUSE_INCOMPLETE');
      if(subjects.some(s=>a===`${s} are in ${loc}`||a===`${s} am in ${loc}`))return out('PASS','FAIL','BE_AGREEMENT');
      if(subjects.some(s=>['on','under','near'].some(p=>a===`${s} is ${p} ${loc}`)))return out('FAIL','PASS','LOCATION_MEANING');
      if(subjects.some(s=>a===`${s} is not in ${loc}`))return out('FAIL','UNKNOWN','MEANING_REVIEW');
      if(a===`the ${t.noun} is in ${t.container}`||a===`it is in ${t.container}`)return out('PASS','FAIL','ARTICLE_SELECTION');
      return out('UNKNOWN','UNKNOWN','MANUAL_REVIEW');
    }
    return out('UNKNOWN','UNKNOWN','MANUAL_REVIEW');
  }
  const hintFor=c=>({ARTICLE_SELECTION:'注意冠詞：先判斷是否首次介紹，再留意冠詞後第一個發音。',CLAUSE_INCOMPLETE:'意思已表達。這次目標是完整句子，請確認有主詞、動詞及必要資訊。',BE_AGREEMENT:'檢查主詞是單數還是複數，以及相符的 BE 動詞。',LOCATION_MEANING:'重新確認情境是「在裡面」，而不是其他位置。',MEANING_OR_LEXICAL_REVIEW:'先確認物件或描述是否符合中文提示；可能需要核對詞義，不能只從這個答案判定原因。',MEANING_REVIEW:'重新確認句子的意思是否符合情境。'})[c]||'這個回答超出原型規則，需人工複核。';
  function current(){return state.completed?null:tasks[state.taskId]}
  function advance(){state.index++;state.stage='NONE';if(state.index>=main.length){state.completed=true;state.taskId=null;return;}state.taskId=main[state.index]}
  function finishMain(t){if(t.probe&&state.stage!=='NONE'){state.taskId=t.probe;state.stage='NONE';return 'REASSESS_NEW_ITEM'} advance();return state.completed?'COMPLETE':'NEXT'}
  function submit(answer){
    if(state.completed)throw Error('Session complete');if(typeof answer!=='string'||!answer.trim())throw Error('請輸入回答');if(answer.length>500)throw Error('回答過長，請使用短句');
    const t=current(),stage=state.stage,result=score(t,answer),prev=state.attempts.filter(x=>x.task_id===t.id).length;
    const rec={task_id:t.id,scene:t.scene,phase:t.phase,attempt_no:prev+1,source_ids:t.source_ids,egp_refs:t.egp_refs,evp_rows:t.evp_rows,modality:'WRITTEN_TEXT',assistance_level:stage,answer,meaning:result.meaning,target_form:result.form,category:result.category,independent:stage==='NONE',independent_target_evidence:stage==='NONE'&&result.pass,prior_intervention: t.phase==='reassessment'||state.assistedMain.length>0,prior_exposure:'UNKNOWN',vocabulary_prerequisites:'NOT_VERIFIED',transfer_claim:false,timestamp:now(),mastery_claim:false,delayed_retention:'NOT_TESTED'};
    state.attempts.push(rec);
    if(t.phase==='reassessment'||t.phase==='transfer'){
      // Keep first-pass transfer/reassessment separate; no answer shown in advance.
      if(!result.pass)state.reviewRequired.push(t.id);advance();return {rec,action:state.completed?'COMPLETE':'NEXT',feedback:result.pass?'本題目標達成。':hintFor(result.category)+' 本次保留待複核，不把它算作獨立達標。'};
    }
    if(result.category==='MANUAL_REVIEW'){state.reviewRequired.push(t.id);advance();return {rec,action:state.completed?'COMPLETE':'NEXT',feedback:'這個回答可能合理，但超出原型可判定範圍，交由人工複核。'};}
    if(result.pass){const action=finishMain(t);return {rec,action,feedback:stage==='NONE'?'本題目標達成。':'在支援下完成；不計為獨立達標，接著用不同題目重新驗證。'};}
    if(stage==='NONE'){state.assistedMain.push(t.id);state.stage='PROMPT';return {rec,action:'HINT',feedback:result.category==='ARTICLE_SELECTION'&&t.kind==='location'?'這些物件已經介紹過，請檢查指涉已知物件的限定詞。':hintFor(result.category)};}
    if(stage==='PROMPT'){state.stage='MODEL';return {rec,action:'MODEL',feedback:'示範：'+t.model+'。請再試一次；這次屬模仿練習。'};}
    state.reviewRequired.push(t.id);const action=finishMain(t);return {rec,action,feedback:'示範後仍需補強；保留紀錄，改用不同題目檢查。'};
  }
  function exportEvidence(){return JSON.parse(JSON.stringify({...state,summary:{attempts:state.attempts.length,independent_target_evidence:state.attempts.filter(x=>x.independent_target_evidence).length,assisted_attempts:state.attempts.filter(x=>!x.independent).length,transfer_first_pass:state.attempts.filter(x=>x.phase==='transfer').map(x=>({task_id:x.task_id,pass:x.independent_target_evidence})),review_required:state.reviewRequired,learner_outcome:'NOT_VERIFIED',delayed_retention:'NOT_TESTED',vocabulary_prerequisites:'NOT_VERIFIED',transfer_claim:false,mastery_claim:false}}));}
  return {state,current,score,submit,exportEvidence};
}
if(typeof module!=='undefined')module.exports={createPilot};
