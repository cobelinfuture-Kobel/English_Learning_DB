import {readFileSync} from 'node:fs';
import {compare} from './compare_sequences.mjs';
const load=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
function audit(compare,j,d,m,c,a){
 const orig=compare(d,m,c,a,j.config);if(JSON.stringify(orig)!==JSON.stringify(j.comparison))throw Error("baseline replay mismatch");
 const cases=[
 ["unknown_scope_move",(d,m,c,a,x)=>x.move_scopes["NOT_REAL.S99"]="A1_N"],
 ["unknown_packet_move",(d,m,c,a,x)=>x.whole_packet_moves.push(["NOT_REAL","A1_N"])],
 ["incorrect_origin_packet",(d)=>{const a=d.packets[0].scopes[0],b=d.packets[1].scopes[0];[a.rows,b.rows]=[b.rows,a.rows]}],
 ["duplicate_task_block_id",(d,m,c,a,x)=>x.blocks[1][0]=x.blocks[0][0]],
 ["stage_unknown_row",(d,m,c,a,x)=>x.stages[0].row=999999],
 ["stage_wrong_first_window",(d,m,c,a,x)=>x.stages[0].first="A1_B"],
 ["stage_gap_row",(d,m,c,a,x)=>x.stages[0].row=81],
 ["duplicate_outcome_id",(d,m,c)=>c.assessments[1].id=c.assessments[0].id],
 ["A1_outcome_to_A2",(d,m,c,a,x)=>x.extraOutcomeAnchors[c.assessments.find(o=>o.level==="A1").id]="G01a"],
 ["missing_test_endpoint",(d,m,c,a,x)=>x.checks[0].prereq=999999],
 ["empty_checks",(d,m,c,a,x)=>x.checks=[]],
 ["held_stage",(d,m,c,a,x)=>x.stages[0].row=347]];
 const mutations=cases.map(([id,mut])=>{const args=JSON.parse(JSON.stringify([d,m,c,a,j.config]));mut(...args);try{const o=compare(...args);return{id,rejected:false,alignment:o.outputs[2].metrics.target_order_aligned,total:o.outputs[2].metrics.target_order_total}}catch(e){return{id,rejected:true,error:String(e)}}});
 const plan=orig.outputs[2],ledger=new Map(c.egp_admission_ledger.map(x=>[x.row,x])),rowstart=new Map(plan.windows.flatMap(w=>w.new_rows.map(r=>[r,w.window]))),blockids=orig.taskBlocks.map(x=>x.id),oids=orig.outcomes.map(x=>x.id);
 const current={wrong_origin_rows:d.packets.flatMap(p=>p.scopes.flatMap(s=>s.rows.filter(r=>ledger.get(r)?.packet!==p.packet))),wrong_stage_rows:orig.stages.filter(s=>rowstart.get(s.row)!==s.first_window||!rowstart.has(s.row)).map(s=>s.row),duplicate_block_ids:blockids.length-new Set(blockids).size,duplicate_outcomes:oids.length-new Set(oids).size,level_mismatch:orig.outcomes.filter(o=>(o.level==="A1")!==o.research_anchor.startsWith("A1_")).map(o=>o.id)};
 const stageOverlap=orig.stages.flatMap(s=>s.later_windows.map(w=>({row:s.row,window:w,already_review:plan.windows[w-1].review_rows.includes(s.row)})));
 const trials=[];for(const proper of ["A1_N","A1_B"])for(const adj of ["A1_A","A1_E"])for(const should of ["G06b","G10a"])for(const shall of ["G09a","G10b"]){
 const cfg=JSON.parse(JSON.stringify(j.config));cfg.move_scopes={"A1_Q.S04":adj,"G11b.S03":should,"G06b.S02":shall};if(proper==="A1_B")cfg.move_scopes["A1_N.S03"]=proper;const out=compare(d,m,c,a,cfg).outputs[2];const combined=out.windows.map(w=>w.new_rows.length+w.review_rows.length+orig.stages.filter(s=>s.later_windows.includes(w.window)&&!w.review_rows.includes(s.row)&&!w.new_rows.includes(s.row)).length);
 trials.push({proper,adj,should,shall,metrics:out.metrics,peak_with_distinct_stage_rows:Math.max(...combined)})}
 const chosen=trials.find(x=>x.proper==="A1_B"&&x.adj==="A1_E"&&x.should==="G10a"&&x.shall==="G10b"),alternative=trials.find(x=>x.proper==="A1_B"&&x.adj==="A1_E"&&x.should==="G06b"&&x.shall==="G10b");
 return {exact_replay:true,mutations,mutation_total:mutations.length,unexpectedly_accepted:mutations.filter(x=>!x.rejected).length,current,stageOverlap,stage_count:stageOverlap.length,stage_overlap_count:stageOverlap.filter(x=>x.already_review).length,trials,chosen,alternative};
}
const x=audit(compare,load('./MR138_sequence_comparison.json'),load('../curriculum137/MR137_scope_refinement.json'),load('../curriculum133/A1_A2_integrated_spiral_candidate.json'),load('../curriculum134/MR134_acceptance_contract.json'),load('../curriculum135/MR135_global_audit_decision.json'));
const expected=load('./MR138_pre_MR139_audit.json').results;
if(JSON.stringify(x)!==JSON.stringify(expected))throw Error('audit result mismatch');
console.log(JSON.stringify(x,null,2));
