// MR134 research-only contract validator; no actual release or mastery mutation.
export const required=["source_identity_verified","rights_verified","form_meaning_use_reviewed","target_context_reviewed","prerequisite_reviewed","independent_content_reviewed","assessment_design_reviewed"];
export function contentGate(row,evidence,policy){
 const failures=[];
 if(!row||!["SOURCE_CANDIDATE_REVIEW_REQUIRED","SEQUENCE_DEFERRED","DIRECT_GIU_GAP"].includes(row.disposition))failures.push("SOURCE_STATE_BLOCKED");
 if(!row||row.admission!=="NOT_APPROVED")failures.push("UNEXPECTED_BASE_STATE");
 for(const k of required)if(evidence?.[k]!==true)failures.push("MISSING_"+k);
 if(row?.disposition==="SEQUENCE_DEFERRED"&&evidence?.sequence_disposition_resolved!==true)failures.push("SEQUENCE_UNRESOLVED");
 if(row?.disposition==="DIRECT_GIU_GAP"&&evidence?.direct_gap_disposition_resolved!==true)failures.push("DIRECT_GAP_UNRESOLVED");
 if(evidence?.source_hold_conflict!==false)failures.push("HOLD_CONFLICT_UNKNOWN_OR_TRUE");
 if(policy?.operator_approved!==true)failures.push("OPERATOR_APPROVAL_MISSING");
 if(policy?.g05_handoff!=="UNLOCKED"||policy?.execution_allowed!==true||policy?.effective!==true||policy?.shadow_only!==false)failures.push("PROJECT_GATE_LOCKED");
 return {status:failures.length?"BLOCKED":"READY_FOR_SEPARATE_RELEASE_REVIEW",failures,canonical_admission:false,execution_allowed:false};
}
export function learnerGate(attempt,domain,target){
 const failures=[];
 if(!target||attempt?.outcome_id!==target.id||target.domain!==domain)failures.push("WRONG_OUTCOME");
 if(attempt?.material_approved!==true)failures.push("UNAPPROVED_MATERIAL");
 if(attempt?.actual_learner!==true)failures.push("NO_ACTUAL_LEARNER");
 if(attempt?.unseen!==true||attempt?.answer_exposed!==false)failures.push("EXPOSURE");
 if(attempt?.support_logged!==true||attempt?.response_recorded!==true||attempt?.scoring_evidence_present!==true)failures.push("MISSING_ATTEMPT_EVIDENCE");
 if(domain==="L"&&(attempt?.audio_validated!==true||attempt?.transcript_visible!==false))failures.push("LISTENING_NOT_ISOLATED");
 if(domain==="SP"&&attempt?.actual_speech!==true)failures.push("NO_SPEECH");
 if(domain==="SI"&&(attempt?.actual_speech!==true||attempt?.partner_contingent_response!==true))failures.push("NO_RECIPROCAL_SPEECH");
 if(domain==="R"&&attempt?.text_present!==true)failures.push("NO_TEXT");
 if(domain==="W"&&attempt?.actual_written_response!==true)failures.push("NO_WRITTEN_RESPONSE");
 if(domain==="M"&&(attempt?.source_present!==true||attempt?.recipient_specified!==true||attempt?.actual_relay!==true))failures.push("NO_MEDIATION");
 if(domain==="LP"&&(attempt?.subskill_specified!==true||((attempt?.subskill==="phonology")&&(attempt?.actual_speech!==true||attempt?.audio_validated!==true))))failures.push("SUBSKILL_EVIDENCE_MISSING");
 return {status:failures.length?"INSUFFICIENT_EVIDENCE":"SCORABLE_ATTEMPT_NOT_LEVEL_PASS",failures,mastery:false,cefr_certification:false};
}
