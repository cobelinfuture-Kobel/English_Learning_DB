"""ELS research scope gate. No third-party dependencies; no formal admission."""
import hashlib, json, sys
from collections import Counter

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def index(records, key):
    result = {x[key]: x for x in records}
    require(len(result) == len(records), 'duplicate '+key)
    return result

def audit(lock, ledger, nodes, expected_digest, requested_handoff=False):
    require(digest(lock) == expected_digest, 'scope lock digest mismatch')
    require(lock['stage'] in ('G03','G04','G05','G06'), 'unknown stage')
    base = index(lock['sources'], 'id')
    rows = index(ledger, 'id')
    targets = index(nodes, 'id')
    require(set(rows) == set(base), 'missing or extra source identity')
    require(not any(n.get('canonical_admission') is not False or n.get('formal_merge') is not False or n.get('hard_dependency') is not False for n in nodes), 'research boundary violation')
    used=set(); counts=Counter(); families={f:[] for f in lock['families']}
    for sid, b in base.items():
        r=rows[sid]; status=r['status']; counts[status]+=1
        require(status in ('NORMALIZED','PENDING','BLOCKED','DEFERRED_APPROVED'), 'invalid disposition')
        require(r['source_hash']==b['source_hash'], 'source identity/evidence changed')
        require(r.get('canonical_admission') is False and r.get('formal_merge') is False, 'source admission violation')
        links=r.get('node_ids',[])
        require(len(set(links))==len(links) and set(links)<=set(targets), 'invalid candidate references')
        if status=='NORMALIZED':
            require(bool(links) and bool(r.get('reason')) and bool(r.get('review_evidence')), 'normalization without traceable rationale')
            for nid in links:
                require(sid in targets[nid]['source_ids'], 'nonreciprocal provenance')
            used.update(links)
        else:
            require(not links, 'unresolved source attached to candidate')
        if status=='DEFERRED_APPROVED':
            require(bool(r.get('reason')) and sid in lock['approved_deferrals'] and r.get('approval')==lock['approved_deferrals'][sid], 'unapproved deferral')
        if status=='BLOCKED': require(bool(r.get('reason')), 'missing blocker')
        if b.get('family') is not None: families[b['family']].append(status)
    require(used==set(targets), 'orphan candidate')
    for nid,n in targets.items():
        require(bool(n.get('form')) and bool(n.get('meaning_use')) and bool(n.get('boundary')) and bool(n.get('review_evidence')), 'incomplete candidate specification')
        require(bool(n['source_ids']) and len(set(n['source_ids']))==len(n['source_ids']) and set(n['source_ids'])<=set(base), 'candidate provenance outside scope')
        require(all(nid in rows[s]['node_ids'] and rows[s]['status']=='NORMALIZED' for s in n['source_ids']), 'nonreciprocal candidate provenance')
    def group(ids):
        c=Counter(rows[s]['status'] for s in ids)
        return {'total':len(ids),'normalized':c['NORMALIZED'],'deferred':c['DEFERRED_APPROVED'],'blocked':c['BLOCKED'],'pending':c['PENDING'],'unaccounted':0}
    groups={k:group([s for s,b in base.items() if b['kind']==k]) for k in sorted({b['kind'] for b in base.values()})}
    groups['spiral_subset']=group([s for s,b in base.items() if b.get('spiral')])
    closed=sum(bool(v) and all(s in ('NORMALIZED','DEFERRED_APPROVED') for s in v) for v in families.values())
    ready=bool(base) and counts['NORMALIZED']+counts['DEFERRED_APPROVED']==len(base) and closed==len(families)
    require(not requested_handoff or ready, 'handoff locked: global scope unfinished')
    return {'total':len(base),'normalized':counts['NORMALIZED'],'deferred':counts['DEFERRED_APPROVED'],'blocked':counts['BLOCKED'],'pending':counts['PENDING'],'unaccounted':0,'groups':groups,'giu_families_source_disposition_complete':closed,'giu_families_total':len(families),'research_candidate_count':len(targets),'scope_coverage_ready':ready,'handoff_ready':False,'handoff_requires_additional_semantic_acceptance':True,'canonical_admission':False}

if __name__=='__main__':
    # Expected digest must be supplied from the prior approved handoff, not recalculated from a proposed lock.
    lock,ledger,nodes=[json.load(open(p,encoding='utf-8')) for p in sys.argv[1:4]]
    print(json.dumps(audit(lock,ledger,nodes,sys.argv[4], '--request-handoff' in sys.argv[5:]),ensure_ascii=False,indent=2))
