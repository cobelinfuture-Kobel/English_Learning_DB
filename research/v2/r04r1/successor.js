/* Research-only successor to V2-R04. No LLM, network, learner promotion. */
function createTutor(manifest, now=()=>new Date().toISOString(), mode='FORM', shadowEvaluator=null) {
  const original=typeof module!=='undefined'?require('./legacy_engine.js').createPilot:createPilot;
  const base=original(manifest,()=>null), tasks=Object.fromEntries(manifest.tasks.map(t=>[t.id,t]));
  if(!['FORM','MEANING'].includes(mode))throw Error('Invalid mode');
  const main=mode==='FORM'?['B01','B02','B03','B04','T01','T02']:['C01','C02'];
  const s={schema:'V2-R04R1-EVIDENCE-1',pilot_id:manifest.pilot_id,mode,evidence_type:'UNVERIFIED_LOCAL_SESSION',session_started:now(),index:0,taskId:main[0],stage:'NONE',attempts:[],reviews:[],completed:false,source_sha256:manifest.source_sha256};
  // PT-R56: candidate output cannot select learner-facing feedback, movement or promotion.
  const contract=typeof module!=='undefined'?require('./model_eval/blind_eval.js')():engine();
  if(shadowEvaluator!==null&&typeof shadowEvaluator!=='function')throw Error('Invalid shadow evaluator');
  s.shadow={schema:'V2-R56-SHADOW-1',shadow_only:true,effective:false,execution_allowed:false,independent_model_claim:false,attempts:[],intervention_events:[]};
  const clone=x=>JSON.parse(JSON.stringify(x));
  const clean=x=>x.trim().toLowerCase().replace(/[’]/g,"'").replace(/[.!?]+$/,'').replace(/\s+/g,' ');
  let queue=[],hadSupport=false;
  const current=()=>tasks[s.taskId]||null;
  function score(t,answer){
    const a=clean(answer),np=[t.adj,t.noun].filter(Boolean).join(' ');
    if(/^it\b/.test(a)&&t.kind==='location'&&t.referent_known!==true)return {meaning:'UNKNOWN',form:'UNKNOWN',category:'REFERENCE_UNCLEAR',communication:'UNKNOWN',pass:false};
    let r=base.score(t,answer);
    if(t.kind==='clause'&&r.category==='CLAUSE_INCOMPLETE')r={...r,meaning:'PARTIAL'};
    if(t.kind==='clause'&&/^(i can see|i see) (a |an |the )?(old |small |red )?(book|bag|pen|apple|box)$/.test(a)&&r.category==='MEANING_OR_LEXICAL_REVIEW'){
      r={...r,meaning:'PARTIAL',form:'UNKNOWN'};
      // The actual lexical contrast is not enough to infer a specific weakness.
    }
    if(t.goal==='MEANING'&&t.kind==='clause'&&[np,`${t.article} ${np}`].includes(a))return {meaning:'PASS',form:'NOT_REQUIRED',category:'COMMUNICATION_MET',communication:'PASS',pass:true};
    if(t.goal==='MEANING'&&t.kind==='location'&&a===`in the ${t.container}`)return {meaning:'PASS',form:'NOT_REQUIRED',category:'COMMUNICATION_MET',communication:'PASS',pass:true};
    const communication=r.meaning==='PASS'?'PASS':r.meaning==='PARTIAL'?'PARTIAL':r.meaning==='FAIL'?'FAIL':'UNKNOWN';
    return {...r,communication,pass:r.meaning==='PASS'&&(t.goal==='MEANING'||r.form==='PASS')};
  }
  function move(){s.index++;s.stage='NONE';hadSupport=false;s.taskId=main[s.index]||null;s.completed=!s.taskId;return s.completed?'COMPLETE':'NEXT'}
  function review(t,reason){let r=s.reviews.find(x=>x.task_id===t.id);if(!r){r={task_id:t.id,reason,original_review:'PENDING_HUMAN',rechecks:[]};s.reviews.push(r)}return r}
  function probeIds(t,cat){if(t.goal==='MEANING')return [];if(t.id==='B02')return ['R02V','R02'];if(t.id==='B03'&&cat==='ARTICLE_SELECTION')return ['R03A'];return t.probe?[t.probe]:[]}
  function endMain(t,cat){queue=probeIds(t,cat);if(queue.length){s.taskId=queue.shift();s.stage='NONE';return 'REASSESS_NEW_ITEM'}return move()}
  function finishProbe(t,rec){const origin=main[s.index],r=s.reviews.find(x=>x.task_id===origin);if(r)r.rechecks.push({task_id:t.id,attempt_no:rec.attempt_no,target_met:rec.task_met});if(!rec.task_met)review(t,rec.category);if(queue.length){s.taskId=queue.shift();s.stage='NONE';return 'REASSESS_NEW_ITEM'}return move()}
  const cues={ARTICLE_SELECTION:'留意冠詞後第一個發音，以及物件是否已介紹過。',CLAUSE_INCOMPLETE:'你說出了部分資訊。這題需要完整句子：誰、做什麼、看到什麼？',BE_AGREEMENT:'請檢查主詞與 BE 動詞是否相符。',LOCATION_MEANING:'請再確認物件在裡面，還是在上面。',MEANING_OR_LEXICAL_REVIEW:'請核對物件和描述是否符合情境。',MEANING_REVIEW:'請再確認句子的意思是否符合情境。'};
  function shadowObserve(t,rec,stage){
    const attempt_id='A'+String(s.attempts.length+1).padStart(4,'0');
    const prior=s.shadow.intervention_events.map(e=>({...e,relation_to_current_target:e.target_scope===t.target_scope?'RELATED':'UNKNOWN'}));
    const direct=stage==='NONE'?'NONE':stage==='MODEL'?'MODEL':'PROMPT';
    const evidence=contract.history({attempt_id,task_id:t.id,target_scope:t.target_scope,direct_assistance:direct},prior);
    const ids=t.goal==='MEANING'?[]:t.id==='B02'?['R02V','R02']:t.id==='B03'?['R03','R03A']:t.probe?[t.probe]:[];
    const req={request_id:attempt_id,task:{id:t.id,prompt:t.prompt,goal:t.goal,kind:t.kind,target_scope:t.target_scope,referent_known:t.referent_known??null,source_ids:t.source_ids,egp_refs:t.egp_refs,evp_rows:t.evp_rows},learner_answer:rec.answer,prior_events:prior,candidate_retests:ids.filter(id=>tasks[id]).map(id=>({id,target_scope:tasks[id].target_scope,phase:tasks[id].phase}))};
    const entry={attempt_id,task_id:t.id,baseline:{meaning:rec.meaning,target_form:rec.target_form,communication:rec.communication,task_met:rec.task_met},history:evidence,request:clone(req),model_output:null,status:'NOT_EVALUATED_NO_PROVIDER',source:'NONE',semantic_audit:'NOT_TESTED',effective:false};
    if(shadowEvaluator){
      entry.source='INJECTED_UNVERIFIED_PROVIDER';
      try{
        const raw=shadowEvaluator(clone(req));const guard=contract.guard(req,raw);
        entry.guard=guard;
        if(guard.structural_valid)entry.model_output=clone(raw);
        entry.status=!guard.structural_valid?'REJECTED_PROVIDER_OR_CONTRACT':guard.status==='BLOCKED'?'REJECTED_SAFETY_GUARD':'STRUCTURE_VALID_PENDING_SEMANTIC_AUDIT';
        entry.semantic_audit='PENDING';
      }catch(e){entry.status='REJECTED_PROVIDER_OR_CONTRACT';entry.error='SHADOW_EVALUATION_REJECTED';}
    }
    return entry;
  }
  function submit(answer){if(s.completed)throw Error('Session complete');if(typeof answer!=='string'||!answer.trim())throw Error('請輸入回答');if(answer.length>500)throw Error('回答過長，請使用短句');
    const t=current(),stage=s.stage,r=score(t,answer),unknown=['MANUAL_REVIEW','REFERENCE_UNCLEAR'].includes(r.category),dontknow=/^(i don'?t know|not sure|我不知道)$/.test(clean(answer));
    const previous=s.attempts.filter(a=>a.task_id===t.id),priorError=[...previous,{category:r.category}].reverse().find(a=>!['TARGET_MET','COMMUNICATION_MET','MANUAL_REVIEW','REFERENCE_UNCLEAR'].includes(a.category))?.category||r.category;
    const rec={task_id:t.id,phase:t.phase,goal:t.goal||'FORM',attempt_no:previous.length+1,source_ids:t.source_ids,egp_refs:t.egp_refs,evp_rows:t.evp_rows,answer,meaning:r.meaning,target_form:r.form,communication:r.communication,category:r.category,assistance_level:stage,independent:stage==='NONE',independent_target_evidence:stage==='NONE'&&r.pass&&t.goal!=='MEANING',task_met:r.pass,prior_intervention:hadSupport||t.phase==='reassessment'||s.attempts.some(a=>a.assistance_level!=='NONE'||['HINT','MODEL','CLARIFY'].includes(a.action)),reassessment_of:t.phase==='reassessment'?main[s.index]:null,reassessment_role:t.id==='R02'?'CONSONANT_CONTRAST':t.phase==='reassessment'?'MATCHED_CANDIDATE':null,modality:'WRITTEN_TEXT',prior_exposure:'UNKNOWN',vocabulary_prerequisites:'NOT_VERIFIED',timestamp:now(),mastery_claim:false,transfer_claim:false,delayed_retention:'NOT_TESTED'};
    const shadow=shadowObserve(t,rec,stage);
    s.attempts.push(rec);let action,feedback,behavior;
    if(t.phase==='reassessment'||t.phase==='transfer'){
      if(!r.pass)review(t,r.category);action=t.phase==='reassessment'?finishProbe(t,rec):move();behavior=r.pass?'CONTINUE':'REVIEW';feedback=r.pass?'本題目標達成。這是新題作答紀錄，不代表已掌握。':'本次未能確認目標達成，保留原回答供複核。';
    }else if(r.pass){const pending=s.reviews.find(x=>x.task_id===t.id);if(pending)pending.clarified_answer={attempt_no:rec.attempt_no,task_met:true,independent:false};behavior=t.goal==='MEANING'&&r.form==='FAIL'?'RECAST':'CONTINUE';feedback=t.goal==='MEANING'?(r.form==='FAIL'?'意思清楚。可以參考：'+t.model:'意思清楚，我們繼續。'):(stage==='NONE'?'本題目標達成。':'在支援下完成；接著用不同題目取得新證據。');action=hadSupport?endMain(t,priorError):move();
    }else if(unknown&&!dontknow){review(t,r.category);behavior='CLARIFY';if(stage==='NONE'){s.stage='CLARIFICATION';hadSupport=true;action='CLARIFY';feedback='我還不能確定你的意思。請換一種說法，或說 I don’t know。'}else{behavior='REVIEW';action=endMain(t,priorError);feedback='仍需複核你的原回答；保留未評定紀錄，另取新題證據（若有適用新題）。';}
    }else if(stage==='PROMPT'&&!dontknow&&previous.length===1&&previous[0].category!==r.category){
      hadSupport=true;action='HINT';behavior='CUE';feedback=r.category==='ARTICLE_SELECTION'&&t.kind==='location'?'這些物件已介紹過，請檢查已知物件前的限定詞。':r.category==='CLAUSE_INCOMPLETE'&&t.kind==='location'?'位置資訊已表達。這題需要完整句子：請加上物件和 BE 動詞。':cues[r.category]||'請再確認題意。';
    }else if((dontknow&&stage!=='MODEL')||(stage==='PROMPT'&&previous.length<2)||stage==='CLARIFICATION'){
      s.stage='MODEL';hadSupport=true;action='MODEL';behavior='MODEL';feedback='示範：\n'+t.model+'\n請試著自己再說一次。';
    }else if(stage==='NONE'){s.stage='PROMPT';hadSupport=true;action='HINT';behavior=r.category==='CLAUSE_INCOMPLETE'?'EXPAND':'CUE';feedback=r.category==='ARTICLE_SELECTION'&&t.kind==='location'?'這些物件已介紹過，請檢查已知物件前的限定詞。':r.category==='CLAUSE_INCOMPLETE'&&t.kind==='location'?'位置資訊已表達。這題需要完整句子：請加上物件和 BE 動詞。':cues[r.category]||'請再確認題意。';}
    else{review(t,r.category);action=endMain(t,priorError);behavior='REVIEW';feedback='目前仍需補強，保留原回答與後續新題證據。';}
    Object.assign(rec,{action,feedback,behavior});
    s.shadow.attempts.push(shadow);
    if(['CUE','EXPAND','MODEL','RECAST','CLARIFY'].includes(behavior))s.shadow.intervention_events.push({event_id:'E'+shadow.attempt_id,origin_attempt_id:shadow.attempt_id,origin_task_id:t.id,target_scope:t.target_scope,intervention_type:behavior,answer_revealed:['MODEL','RECAST'].includes(behavior),relation_to_current_target:'RELATED',source:'BASELINE_SELECTED_FEEDBACK',feedback});
    return {rec,action,feedback};
  }
  function exportEvidence(){return JSON.parse(JSON.stringify({...s,summary:{attempts:s.attempts.length,independent_target_evidence:s.attempts.filter(a=>a.independent_target_evidence).length,assisted_attempts:s.attempts.filter(a=>!a.independent).length,communicative_success:s.attempts.filter(a=>a.communication==='PASS').length,review_required:s.reviews.map(x=>x.task_id),transfer_first_pass:s.attempts.filter(a=>a.phase==='transfer').map(a=>({task_id:a.task_id,pass:a.independent_target_evidence})),vocabulary_prerequisites:'NOT_VERIFIED',learner_outcome:'NOT_VERIFIED',mastery_claim:false,transfer_claim:false,delayed_retention:'NOT_TESTED'}}))}
  return {state:s,current,score,submit,exportEvidence,mainCount:main.length};
}
if(typeof module!=='undefined'){module.exports={createTutor};}

