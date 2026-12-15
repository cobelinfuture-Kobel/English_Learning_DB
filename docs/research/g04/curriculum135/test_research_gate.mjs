import {readFileSync} from 'node:fs';
import {createResearchGate} from './research_gate.mjs';
const c=JSON.parse(readFileSync(process.argv[2]??new URL('../curriculum134/MR134_acceptance_contract.json',import.meta.url),'utf8'));
const g=createResearchGate(c),tests=[];
function test(n,v){if(!v)throw Error(n);tests.push(n)}
const r={id:'synthetic-ref',sha256:'0'.repeat(64)};
const candidate=c.egp_admission_ledger.find(x=>x.disposition==='SOURCE_CANDIDATE_REVIEW_REQUIRED');
const e={row:candidate.row,source_ref:r,review_ref:r,assessment_ref:r,source_hold_conflict:false,source_identity_verified:true,rights_verified:true,form_meaning_use_reviewed:true,target_context_reviewed:true,prerequisite_reviewed:true,independent_content_reviewed:true,assessment_design_reviewed:true};
const content=(id,x)=>g.inspectContent(id,x);
test('complete_metadata_still_locked',content(candidate.row,e).metadata==='COMPLETE_NOT_VERIFIED'&&!content(candidate.row,e).execution_allowed);
test('unknown_id',content(999999,{...e,row:999999}).errors.includes('UNKNOWN_ROW'));
test('wrong_evidence_row',content(candidate.row,{...e,row:999}).errors.includes('EVIDENCE_TARGET_MISMATCH'));
test('no_reference',content(candidate.row,{...e,review_ref:undefined}).errors.includes('MISSING_ARTIFACT_REFERENCE'));
test('bad_digest',content(candidate.row,{...e,review_ref:{id:'x',sha256:'x'}}).metadata==='INCOMPLETE');
test('string_id',content(String(candidate.row),e).errors.includes('UNKNOWN_ROW'));
test('fake_policy_no_unlock',content(candidate.row,{...e,operator_approved:true,g05_handoff:'UNLOCKED',effective:true,execution_allowed:true}).status==='BLOCKED_RESEARCH_LOCK');
for(const st of ['TEACHING_HOLD','QUARANTINE','SEQUENCE_DEFERRED','DIRECT_GIU_GAP']){const t=c.egp_admission_ledger.find(x=>x.disposition===st);test('reject_'+st,content(t.row,{...e,row:t.row}).metadata==='INCOMPLETE')}
test('all_400_locked',c.egp_admission_ledger.every(t=>content(t.row,{...e,row:t.row}).status==='BLOCKED_RESEARCH_LOCK'));
const modalities={L:'audio_comprehension',R:'reading',SP:'speech',SI:'dialogue',W:'writing',M:'relay',LP:'speech'};
function record(t){return {outcome_id:t.id,domain:t.domain,attempt_id:'test',learner_pseudonym:'synthetic-test-only',material_id:'m',material_version:'v1',stimulus_id:'s',scorer_id:'test',rubric_version:'v1',timestamp:'2026-12-14T00:00:00Z',response_ref:r,stimulus_ref:r,score_evidence_ref:r,material_review_ref:r,synthetic:false,actual_learner:true,mode:'unseen',unseen:true,answer_exposed:false,support_type:'none',support_count:0,support_logged:true,error_tags:[],dimension_results:t.contract.dimensions.map(d=>({dimension:d,applicable:true,score:'2_DEMONSTRATED'})),modality:modalities[t.domain],audio_validated:true,transcript_visible:false,text_present:true,text_evidence_present:true,actual_speech:true,read_aloud_only:false,partner_contingent_response:true,information_gap:true,actual_written_response:true,copied:false,source_ref:r,recipient_role:'peer',actual_relay:true,subskill:'phonology',contextual_task:true}}
const R=record(c.assessments.find(x=>x.domain==='R'));
for(const d of Object.keys(modalities)){const a=record(c.assessments.find(x=>x.domain===d)),v=g.inspectAttempt(a);test('synthetic_shape_'+d,v.status==='METADATA_COMPLETE_NOT_VERIFIED'&&!v.scorable&&!v.mastery)}
for(const [name,delta] of [['unknown_domain',{domain:'X'}],['unknown_outcome',{outcome_id:'x'}],['flags_only',{response_ref:undefined}],['fake_digest',{score_evidence_ref:{id:'x',sha256:'bad'}}],['empty_dimensions',{dimension_results:[]}],['missing_core',{dimension_results:R.dimension_results.slice(1)}],['duplicate_dimension',{dimension_results:R.dimension_results.map(()=>R.dimension_results[0])}],['invalid_score',{dimension_results:R.dimension_results.map(x=>({...x,score:'PASS'}))}],['missing_support',{support_count:-1}],['missing_stimulus',{stimulus_id:''}],['invalid_date',{timestamp:'yesterday'}],['answer_exposed',{answer_exposed:true}],['synthetic_attempt',{synthetic:true}],['no_learner',{actual_learner:false}],['no_text_evidence',{text_evidence_present:false}],['core_na',{dimension_results:R.dimension_results.map(x=>({...x,applicable:false,score:'NOT_ASSESSED',reason:'skip'}))}]])test(name,g.inspectAttempt({...R,...delta}).status==='INSUFFICIENT_METADATA');
for(const [d,name,delta] of [['L','transcript',{transcript_visible:true}],['L','no_audio',{audio_validated:false}],['SP','read_aloud',{read_aloud_only:true}],['SI','no_partner',{partner_contingent_response:false}],['SI','no_gap',{information_gap:false}],['W','copy',{copied:true}],['M','no_source',{source_ref:undefined}],['LP','unknown_subskill',{subskill:'made_up'}],['LP','no_phonology_audio',{audio_validated:false}]])test(name,g.inspectAttempt({...record(c.assessments.find(x=>x.domain===d)),...delta}).status==='INSUFFICIENT_METADATA');
test('all_56_synthetic_shapes',c.assessments.every(t=>g.inspectAttempt(record(t)).status==='METADATA_COMPLETE_NOT_VERIFIED'));
console.log(JSON.stringify({status:'PASS',count:tests.length,names:tests,synthetic_only:true},null,2));
