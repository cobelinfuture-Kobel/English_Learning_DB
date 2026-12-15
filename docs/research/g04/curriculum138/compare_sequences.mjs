// MR138 deterministic research-only comparison. No external dependencies.
export function compare(d,m,c,a,config){
 const fail=(s)=>{throw Error(s)},assert=(v,s)=>{if(!v)fail(s)},same=(a,b)=>JSON.stringify([...a].sort())===JSON.stringify([...b].sort());
 const order=m.integrated.order.slice(), ledger=new Map(c.egp_admission_ledger.map(r=>[r.row,r])), scopeRows=d.packets.flatMap(p=>p.scopes.map(s=>({id:s.scope_id,origin:p.packet,rows:s.rows.slice()})));
 const rows=scopeRows.flatMap(s=>s.rows), gap=rows.filter(i=>ledger.get(i).disposition==="DIRECT_GIU_GAP"), active=rows.filter(i=>!gap.includes(i));
 assert(order.length===64&&new Set(order).size===64&&scopeRows.length===234&&rows.length===371&&new Set(rows).size===371&&active.length===355&&gap.length===16,"source conservation");
 assert(ledger.size===400&&rows.every(i=>ledger.get(i).packet&&ledger.get(i).admission==="NOT_APPROVED"&&!["QUARANTINE","TEACHING_HOLD"].includes(ledger.get(i).disposition)),"lock");
 const a2edges=m.A2.packets.flatMap(p=>p.soft_before.map(x=>[x,p.id]));assert(a2edges.length===77,"old A2 edge count");
 const a1edges=[["N","D"],["N","Q"],["B","Y"],["B","A"],["D","A"],["D","L"],["B","E"],["Q","E"],["D","E"],["B","V"],["V","X"],["V","P"],["V","T"],["V","I"],["B","I"],["V","H"],["V","R"],["L","R"],["V","C"],["B","C"],["V","J"],["B","J"],["C","F"],["P","F"]].map(p=>p.map(x=>"A1_"+x));
 const B=order.slice();for(const [x,y] of config.whole_packet_moves){B.splice(B.indexOf(x),1);B.splice(B.indexOf(y),0,x)}
 const plans=[["A_MR135_BLOCK_CONTROL",order,{}],["B_WHOLE_PACKET_REORDER",B,{}],["C_SCOPE_COMPOSITION",order,config.move_scopes]];
 const outputs=plans.map(([id,seq,moves])=>{
  const idx=new Map(seq.map((x,i)=>[x,i+1])), start=new Map(), windows=seq.map((anchor,i)=>({window:i+1,anchor,scope_ids:[],new_rows:[],review_rows:[],gap_rows:[]}));
  for(const s of scopeRows){const dest=moves[s.id]||s.origin;assert(idx.has(dest)&&dest.startsWith("A1_")===s.origin.startsWith("A1_"),"level move");const w=windows[idx.get(dest)-1];w.scope_ids.push(s.id);for(const r of s.rows){if(gap.includes(r)){w.gap_rows.push(r);continue}w.new_rows.push(r);start.set(r,w.window)}}
  const reviewWindows=[...windows,...Array.from({length:6},(_,i)=>({window:65+i,anchor:null,scope_ids:[],new_rows:[],review_rows:[],gap_rows:[]}))];
  for(const [r,w] of start)for(const offset of [1,3,6])reviewWindows[w+offset-1].review_rows.push(r);
  assert(same(windows.flatMap(x=>x.new_rows),active)&&same(windows.flatMap(x=>x.gap_rows),gap),"row partition");
  assert(windows.flatMap(x=>x.scope_ids).length===234&&new Set(windows.flatMap(x=>x.scope_ids)).size===234,"scope partition");
  assert(reviewWindows.reduce((n,x)=>n+x.review_rows.length,0)===1065,"review count");
  const edgeConflicts=[...a1edges,...a2edges].filter(([u,v])=>idx.get(u)>=idx.get(v));
  const checkResults=config.checks.map(t=>({...t,prereq_window:start.get(t.prereq),target_window:start.get(t.target),aligned:start.get(t.prereq)<=start.get(t.target)}));
  const metrics={introduction_windows:64,review_tail_windows:6,active_research_rows:355,gap_rows:16,review_row_proxy:1065,peak_new_rows:Math.max(...windows.map(w=>w.new_rows.length)),peak_combined_proxy:Math.max(...reviewWindows.map(w=>w.new_rows.length+w.review_rows.length)),peak_review_rows:Math.max(...reviewWindows.map(w=>w.review_rows.length)),target_order_aligned:checkResults.filter(t=>t.aligned).length,target_order_total:config.checks.length,soft_anchor_conflicts:edgeConflicts.length,whole_packet_anchor_positions_changed:seq.filter((p,i)=>p!==order[i]).length,cross_group_scope_moves:Object.keys(moves).length};
  return {id,metrics,edgeConflicts,checkResults,windows:reviewWindows};
 });
 const selected=outputs[2], index=new Map(selected.windows.filter(w=>w.anchor).map(w=>[w.anchor,w.window]));
 const stages=config.stages.map(s=>{assert(index.has(s.first)&&s.later.every(x=>index.get(x)>index.get(s.first)),"stage ordering "+s.row);return {...s,first_window:index.get(s.first),later_windows:s.later.map(x=>index.get(x)),formal_admission:false}});
 const blockrows=config.blocks.flatMap(b=>b[2]);assert(same(blockrows,order)&&blockrows.every((v,i)=>v===order[i]),"block conservation/order");
 const taskBlocks=config.blocks.map(([id,title,anchors,goal])=>{const wins=anchors.map(a=>selected.windows[index.get(a)-1]);return {id,title,anchors,goal,windows:wins.map(w=>w.window),scope_ids:wins.flatMap(w=>w.scope_ids),new_candidate_rows:wins.flatMap(w=>w.new_rows),gap_only:wins.flatMap(w=>w.gap_rows),assessment:"RESEARCH_TASK_FAMILY_NOT_MATERIAL_OR_UNIT_APPROVAL"}});
 const changes=Object.fromEntries(a.assessment_anchor_successor.map(x=>[x.id,x.to]));Object.assign(changes,config.extraOutcomeAnchors);
 const outcomes=c.assessments.map(o=>({id:o.id,domain:o.domain,level:o.level,original_anchor:o.primary_research_packet,research_anchor:changes[o.id]||o.primary_research_packet,window:index.get(changes[o.id]||o.primary_research_packet),attainment:"NOT_PROVEN",guard:"Task-specific readiness, exact source scope, lexical/chunk supply and actual modality evidence required. Earlier supported previews permitted; anchor is not a pass."}));
 assert(outcomes.length===56&&outcomes.every(o=>Number.isInteger(o.window)),"outcomes");
 const overlays=m.A1.overlays.map(o=>({...o,first_anchor:order[o.first-1],revisit_anchors:o.revisit.map(i=>order[i-1]),first_window:index.get(order[o.first-1]),revisit_windows:o.revisit.map(i=>index.get(order[i-1]))}));
 assert(overlays.length===6,"overlays");
 return {outputs,stages,taskBlocks,outcomes,overlays,counts:{blocks:taskBlocks.length,A1_blocks:taskBlocks.filter(x=>x.id.startsWith("A1")).length,A2_blocks:taskBlocks.filter(x=>x.id.startsWith("A2")).length,stage_revisits:stages.reduce((n,x)=>n+x.later.length,0),anchor_changes:outcomes.filter(o=>o.original_anchor!==o.research_anchor).length}};
}
