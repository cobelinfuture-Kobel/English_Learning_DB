"""Validate the *research* skill graph and inventory. Not a learner assessment."""
import json
from pathlib import Path

def validate(tree, ledger, lessons):
    def check(ok, msg):
        if not ok: raise ValueError(msg)
    check(tree.get('mode') == 'RESEARCH_ONLY' and tree.get('admission_gate') == 'HOLD_R07_MEMBERSHIP_NOT_VERIFIED', 'research gate')
    nodes = tree['nodes']; ids = [a['id'] for a in nodes]; idx = {x:i for i,x in enumerate(ids)}
    check(len(idx) == len(ids), 'duplicate node')
    check(tree['design_policy']['formal_hard_dependencies'] == 0, 'hard dependency policy')
    check(tree['design_policy']['old_unit_dependency'] is False and tree['design_policy']['giU_unit_sequence_authority'] is False, 'legacy route forbidden')
    sources = {x['id']:x for x in ledger['giu']}; egp = {x['row']:x for x in ledger['egp']}; methods = {x['id']:x for x in ledger['methods']}
    for v, size, name in ((sources,753,'GIU'),(egp,981,'EGP'),(methods,224,'methods')):
        check(len(v)==size, name+' denominator')
    expected_edges = set()
    for a in nodes:
        key=a['id']; check(a.get('canonical_admission') is False and a.get('formal_hard_dependency') is False and a.get('gate') == tree['admission_gate'], 'node gate '+key)
        if a['design_status']=='FOUNDATION_NEEDS_EVIDENCE':
            check(not a['giu_ids'] and not a['egp_rows'], 'foundation cannot claim grammar mapping')
        else:
            check(bool(a['giu_ids']) and {x['id'] for x in a['evidence_refs']} == set(a['giu_ids']), 'missing GIU evidence '+key)
        check(set(a['giu_ids']) <= sources.keys() and set(a['egp_rows']) <= egp.keys() and set(a['method_ids']) <= methods.keys(), 'dangling source '+key)
        check({x['row'] for x in a['egp_links']} == set(a['egp_rows']), 'EGP link '+key)
        for x in a['egp_links']:
            check(x['gate']==tree['admission_gate'] and x['descriptor_scope']=='SUBSET_OR_RELATED_ONLY' and bool(x['selected_giu_ids']) and set(x['selected_giu_ids'])<=set(a['giu_ids']), 'mapping scope '+key)
        for field,kind in (('proposed_readiness','PROPOSED_READINESS'),('recycle','RECYCLE_CANDIDATE')):
            for dep in a[field]:
                check(dep in idx and idx[dep] < idx[key], 'cycle or forward/dangling reference '+key)
                expected_edges.add((dep,key,kind))
    actual=[]
    for e in tree['edges']:
        check(e.get('formal_hard_dependency') is False and e.get('source_relation_id') is None and e.get('review')=='PENDING_S08', 'unapproved or held edge')
        actual.append((e['source'],e['target'],e['type']))
    check(len(actual)==len(set(actual)) and set(actual)==expected_edges,'edge inventory')
    for field,table in (('giu_ids',sources),('egp_rows',egp),('method_ids',methods)):
        for k,entry in table.items():
            refs=[a['id'] for a in nodes if k in a[field]]
            check(entry['node_ids']==refs and entry['selected']==bool(refs),'reverse index')
    family_ids=[x for f in ledger['families'] for x in f['selected_ids']+f['pending_ids']]
    check(len(ledger['families'])==29 and len(family_ids)==len(set(family_ids)) and set(family_ids)==sources.keys(),'family ledger')
    milestone_ids=[x for m in tree['milestones'] for x in m['nodes']]
    check(len(milestone_ids)==len(set(milestone_ids)) and set(milestone_ids)=={a['id'] for a in nodes if a['design_status']!='FOUNDATION_NEEDS_EVIDENCE'}, 'milestone scope')
    for l in lessons:
        check(set(l['targets']) <= idx.keys() and all(l.get(k) for k in ('teacher_demo','guided','independent','diagnosis','transfer','review','gate')), 'lesson contract')
    return {'nodes':len(nodes),'edges':len(actual),'milestones':len(tree['milestones']),'lesson_plans':len(lessons),'status':'PASS_SCOPED'}

def read_package(folder):
    return tuple(json.loads((folder/n).read_text(encoding='utf-8')) for n in ('skill_tree.json','source_coverage_ledger.json','guided_lessons_L00_L03.json'))

if __name__=='__main__':
    import sys
    print(json.dumps(validate(*read_package(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)),ensure_ascii=False,indent=2))
