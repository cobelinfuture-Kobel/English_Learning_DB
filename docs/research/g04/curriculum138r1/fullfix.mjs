// MR138R1 research-only successor; trusted pinned authority required.
export function fullfix(compare,input,authority,facetSpec,boundarySpec,allowedMoves){
 const {d,m,c,a,config}=input,assert=(v,msg)=>{if(!v)throw Error(msg)},equal=(x,y)=>JSON.stringify(x)===JSON.stringify(y),seteq=(x,y)=>x.length===y.length&&new Set(x).size===x.length&&new Set(y).size===y.length&&x.every(v=>y.includes(v));
 // Authority is pinned input, not supplied by untrusted candidate. Exact source identities and metadata.
 assert(equal(c.egp_admission_ledger,authority.c.egp_admission_ledger),"ledger identity");
 assert(equal(c.assessments,authority.c.assessments),"assessment authority");
 assert(equal(m.integrated.order,authority.m.integrated.order)&&equal(m.A2.packets,authority.m.A2.packets)&&equal(m.A1.overlays,authority.m.A1.overlays),"baseline sequence authority");
 assert(equal(a.assessment_anchor_successor,authority.a.assessment_anchor_successor),"assessment overlay authority");
 assert(equal(d.packets,authority.d.packets),"scope/packet source identity");
 const ledger=new Map(c.egp_admission_ledger.map(x=>[x.row,x])),packets=new Set(m.integrated.order),scopes=new Map(d.packets.flatMap(p=>p.scopes.map(s=>[s.scope_id,{...s,packet:p.packet,level:p.level}]))),owner=new Map();
 assert(ledger.size===400&&packets.size===64&&scopes.size===234,"inventory counts");
 for(const s of scopes.values())for(const row of s.rows){const l=ledger.get(row);assert(l?.packet===s.packet&&l.level===s.level&&l.admission==="NOT_APPROVED"&&!["QUARANTINE","TEACHING_HOLD"].includes(l.disposition)&&!owner.has(row),"row ownership");owner.set(row,s)}
 const active=[...owner.keys()].filter(row=>ledger.get(row).disposition!=="DIRECT_GIU_GAP");
 assert(owner.size===371&&active.length===355,"active/gap partition");
 const activeSet=new Set(active);
 assert(equal(Object.keys(config.move_scopes).sort(),Object.keys(allowedMoves).sort()),"scope move keys");
 for(const [id,dst] of Object.entries(config.move_scopes))assert(scopes.has(id)&&packets.has(dst)&&allowedMoves[id].includes(dst)&&dst.startsWith("A1_")===scopes.get(id).packet.startsWith("A1_"),"scope move authorization");
 assert(equal(config.whole_packet_moves,authority.config.whole_packet_moves),"whole-packet moves");
 assert(equal(config.checks,authority.config.checks)&&config.checks.length===4&&new Set(config.checks.map(x=>x.id)).size===4&&config.checks.every(x=>activeSet.has(x.prereq)&&activeSet.has(x.target)),"ordering test authority");
 assert(equal(config.stages,authority.config.stages)&&new Set(config.stages.map(x=>x.row)).size===11,"staged source authority");
 assert(equal(config.bridges,authority.config.bridges),"bridge authority");
 assert(equal(config.extraOutcomeAnchors,authority.config.extraOutcomeAnchors),"outcome override authority");
 assert(config.blocks.length===41&&new Set(config.blocks.map(x=>x[0])).size===41&&config.blocks.every((x,i)=>equal(x.slice(0,3),authority.config.blocks[i].slice(0,3))&&typeof x[3]==="string"&&x[3].trim()),"block identity");
 assert(new Set(c.assessments.map(x=>x.id)).size===56,"unique outcome IDs");
 const out=compare(d,m,c,a,config),plan=out.outputs[2],idx=new Map(plan.windows.filter(w=>w.anchor).map(w=>[w.anchor,w.window])),starts=new Map(plan.windows.flatMap(w=>w.new_rows.map(r=>[r,w.window])));
 assert(seteq([...starts.keys()],active),"active starts");
 for(const s of config.stages)assert(activeSet.has(s.row)&&starts.get(s.row)===idx.get(s.first)&&new Set(s.later).size===s.later.length&&s.later.every(x=>packets.has(x)&&idx.get(x)>idx.get(s.first)),"stage source/start/order");
 for(const o of out.outcomes)assert((o.level==="A1")===o.research_anchor.startsWith("A1_"),"outcome level");
 assert(plan.metrics.target_order_aligned===4&&plan.metrics.soft_anchor_conflicts===0,"candidate order");
 // 11 broad rows replaced by 26 scoped targets; other rows retain a target subordinate to existing scope. No new canonical IDs.
 assert(facetSpec.length===11&&seteq(facetSpec.map(x=>x.row),config.stages.map(x=>x.row)),"facet parent inventory");
 const targets=[];const staged=new Map(facetSpec.map(x=>[x.row,x.parts]));
 for(const row of active){const s=owner.get(row),p=staged.get(row),stage=config.stages.find(x=>x.row===row);
  if(p){assert(p.length===1+stage.later.length&&equal(p.map(x=>x.anchor),[stage.first,...stage.later])&&new Set(p.map(x=>x.key)).size===p.length,"facet stage mapping");
   for(const v of p){const w=idx.get(v.anchor);assert(typeof v.scope==="string"&&v.scope.trim()&&["CROSS_SOURCE_APPLICATION","CONSTRUCTION_SUBSCOPE"].includes(v.kind)&&v.linked_rows.includes(row)&&v.linked_rows.every(r=>activeSet.has(r)&&starts.get(r)<=w),"facet scope dependencies");
    targets.push({id:`${s.scope_id}/EGP${row}/${v.key}`,scope_id:s.scope_id,row,source_level:s.level,kind:v.kind,linked_rows:v.linked_rows,description:v.scope,intro:w,anchor:v.anchor,admission:"NOT_APPROVED"})}
  }else{const w=starts.get(row);targets.push({id:`${s.scope_id}/EGP${row}`,scope_id:s.scope_id,row,source_level:s.level,kind:"UNSPLIT_RESEARCH_CANDIDATE",linked_rows:[row],description:s.label,intro:w,anchor:plan.windows[w-1].anchor,admission:"NOT_APPROVED"})}
 }
 assert(targets.length===370&&new Set(targets.map(t=>t.id)).size===370,"target conservation");
 const calendar=Array.from({length:70},(_,i)=>({window:i+1,intro_targets:[],review_targets:[],row_ids:[]}));
 const targetMap=new Map(targets.map(t=>[t.id,t]));for(const t of targets){assert(t.intro>=1&&t.intro<=64,"target intro");calendar[t.intro-1].intro_targets.push(t.id);for(const delta of [1,3,6])calendar[t.intro+delta-1].review_targets.push(t.id)}
 for(const w of calendar){assert(new Set(w.review_targets).size===w.review_targets.length&&w.review_targets.every(id=>targetMap.get(id).intro<w.window),"review after own introduction");w.row_ids=[...new Set([...w.intro_targets,...w.review_targets].map(id=>targetMap.get(id).row))]}
 assert(calendar.reduce((n,w)=>n+w.review_targets.length,0)===1110,"target review total");
 // Readiness report: no source/rights, lexical and modality clearance from planning proxy; keep all outcomes blocked.
 const readiness=out.outcomes.map(o=>{const orig=c.assessments.find(x=>x.id===o.id),b=boundarySpec.filter(x=>x.outcomes.includes(o.id)).map(x=>x.id);return {...o,status:"NOT_READY_FOR_FORMAL_ASSESSMENT",boundary_ids:b,requirements:orig.contract.requirements,dimensions:orig.contract.dimensions,not_substitute:orig.contract.not_substitute,source_scope:orig.source_scope,exact_task_supply:"NOT_PROVEN",rights:"NOT_VERIFIED_FOR_MATERIAL",independent_review:"NOT_DONE",modality_evidence:"NOT_RUN",mastery:false}});
 assert(readiness.length===56&&readiness.every(x=>!x.mastery),"readiness lock");
 const counts={groups:64,scopes:234,source_rows:371,non_gap_rows:355,gaps:16,split_parent_rows:11,staged_targets:26,unsplit_targets:344,total_targets:370,review_target_opportunities:1110,peak_target_new:Math.max(...calendar.map(w=>w.intro_targets.length)),peak_target_combined:Math.max(...calendar.map(w=>w.intro_targets.length+w.review_targets.length)),peak_distinct_rows_combined:Math.max(...calendar.map(w=>w.row_ids.length)),readiness_blocked:56,hard_dependencies:0,admission:0};
 return {comparison:out,targets,calendar,readiness,counts};
}
