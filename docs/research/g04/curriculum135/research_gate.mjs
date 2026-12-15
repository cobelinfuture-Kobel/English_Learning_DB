// MR135: locked research-only metadata inspection. Not an authorization or evidence-authentication boundary.
const nonempty=x=>typeof x==='string'&&x.trim().length>0;
const ref=x=>x&&nonempty(x.id)&&typeof x.sha256==='string'&&/^[a-f0-9]{64}$/.test(x.sha256);
const allowed=new Set(['L','R','SP','SI','W','M','LP']);
const subskills=new Set(['grammar','lexis','spelling','phonology','pragmatics','fluency','cohesion']);
const scores=new Set(['NOT_ASSESSED','0_NOT_DEMONSTRATED','1_PARTIAL','2_DEMONSTRATED']);
const required=['source_identity_verified','rights_verified','form_meaning_use_reviewed','target_context_reviewed','prerequisite_reviewed','independent_content_reviewed','assessment_design_reviewed'];
export function createResearchGate(contract){
 const rows=new Map((contract.egp_admission_ledger??[]).map(r=>[r.row,structuredClone(r)]));
 const outcomes=new Map((contract.assessments??[]).map(o=>[o.id,structuredClone(o)]));
 if(rows.size!==400||contract.egp_admission_ledger.length!==400||outcomes.size!==56||contract.assessments.length!==56||[...rows.values()].some(r=>!Number.isInteger(r.row)||r.admission!=='NOT_APPROVED')||[...outcomes.values()].some(o=>!allowed.has(o.domain)||!Array.isArray(o.contract?.dimensions)||!o.contract.dimensions.length))throw Error('INVALID_RESEARCH_LEDGER');
 function inspectContent(rowId,e={}){
  e=e??{};const r=rows.get(rowId),errors=[];
  if(!r)errors.push('UNKNOWN_ROW');
  if(!r||!['SOURCE_CANDIDATE_REVIEW_REQUIRED','SEQUENCE_DEFERRED','DIRECT_GIU_GAP'].includes(r.disposition))errors.push('SOURCE_STATE_BLOCKED');
  if(e.row!==rowId)errors.push('EVIDENCE_TARGET_MISMATCH');
  for(const k of required)if(e[k]!==true)errors.push('MISSING_'+k);
  if(!ref(e.source_ref)||!ref(e.review_ref)||!ref(e.assessment_ref))errors.push('MISSING_ARTIFACT_REFERENCE');
  if(r?.disposition==='SEQUENCE_DEFERRED'&&!ref(e.sequence_resolution_ref))errors.push('SEQUENCE_UNRESOLVED');
  if(r?.disposition==='DIRECT_GIU_GAP'&&!ref(e.gap_resolution_ref))errors.push('DIRECT_GAP_UNRESOLVED');
  if(e.source_hold_conflict!==false)errors.push('HOLD_CONFLICT_UNKNOWN_OR_TRUE');
  return {status:'BLOCKED_RESEARCH_LOCK',metadata:errors.length?'INCOMPLETE':'COMPLETE_NOT_VERIFIED',errors,canonical_admission:false,execution_allowed:false};
 }
 function inspectAttempt(a={}){
  a=a??{};const t=outcomes.get(a.outcome_id),d=t?.domain,errors=[];
  if(!t||!allowed.has(a.domain)||a.domain!==d)errors.push('UNKNOWN_OR_WRONG_OUTCOME');
  for(const k of ['attempt_id','learner_pseudonym','material_id','material_version','stimulus_id','scorer_id','rubric_version'])if(!nonempty(a[k]))errors.push('MISSING_'+k);
  if(!nonempty(a.timestamp)||!Number.isFinite(Date.parse(a.timestamp)))errors.push('INVALID_TIMESTAMP');
  if(!ref(a.response_ref)||!ref(a.stimulus_ref)||!ref(a.score_evidence_ref)||!ref(a.material_review_ref))errors.push('MISSING_ARTIFACT_REFERENCE');
  if(a.synthetic!==false||a.actual_learner!==true)errors.push('NOT_ACTUAL_LEARNER_RECORD');
  if(!['unseen','delayed'].includes(a.mode)||a.unseen!==true||a.answer_exposed!==false)errors.push('EXPOSURE_OR_MODE');
  if(!nonempty(a.support_type)||!Number.isInteger(a.support_count)||a.support_count<0||a.support_logged!==true)errors.push('SUPPORT_NOT_RECORDED');
  if(!Array.isArray(a.error_tags)||a.error_tags.some(x=>!nonempty(x)))errors.push('ERROR_TAGS_INVALID');
  const dims=t?.contract?.dimensions??[],ds=a.dimension_results;
  if(!Array.isArray(ds)||ds.length!==dims.length||new Set(ds.map(x=>x?.dimension)).size!==dims.length||ds.some(x=>!dims.includes(x?.dimension)||!scores.has(x?.score)||typeof x?.applicable!=='boolean'||(x.applicable&&x.score==='NOT_ASSESSED')||(!x.applicable&&(x.score!=='NOT_ASSESSED'||!x.dimension.endsWith('_where_required')||!nonempty(x.reason)))))errors.push('DIMENSION_EVIDENCE_INVALID');
  if(d==='L'&&(a.modality!=='audio_comprehension'||a.audio_validated!==true||a.transcript_visible!==false))errors.push('LISTENING_MODALITY');
  if(d==='R'&&(a.modality!=='reading'||a.text_present!==true||a.text_evidence_present!==true))errors.push('READING_MODALITY');
  if(d==='SP'&&(a.modality!=='speech'||a.actual_speech!==true||a.read_aloud_only!==false))errors.push('PRODUCTION_MODALITY');
  if(d==='SI'&&(a.modality!=='dialogue'||a.actual_speech!==true||a.partner_contingent_response!==true||a.information_gap!==true))errors.push('INTERACTION_MODALITY');
  if(d==='W'&&(a.modality!=='writing'||a.actual_written_response!==true||a.copied!==false))errors.push('WRITING_MODALITY');
  if(d==='M'&&(a.modality!=='relay'||!ref(a.source_ref)||!nonempty(a.recipient_role)||a.actual_relay!==true))errors.push('MEDIATION_MODALITY');
  if(d==='LP'&&(!subskills.has(a.subskill)||a.contextual_task!==true||(a.subskill==='phonology'&&(a.actual_speech!==true||a.audio_validated!==true||a.modality!=='speech'))))errors.push('LP_SUBSKILL_MODALITY');
  return {status:errors.length?'INSUFFICIENT_METADATA':'METADATA_COMPLETE_NOT_VERIFIED',errors,scorable:false,mastery:false,cefr_certification:false};
 }
 return Object.freeze({inspectContent,inspectAttempt});
}
