"""MR124: read-only frozen App02 inventory and risk triage; not semantic certification."""
import argparse, collections, hashlib, json, sqlite3, tempfile, zipfile
from pathlib import Path

ZIP_SHA = '012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a'
DB_SHA = 'c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
LOCK_SHA = 'af73f725833b101c729c603daf90b28bc6bb57c82f1a9c13ab26e8eeecab91e9'
def sha(b): return hashlib.sha256(b).hexdigest()
def dg(x): return sha(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())
def require(ok, label):
    if not ok: raise ValueError(label)
def scope_candidate(t):
    return any(s in t for s in ('PENDING_EQUIVALENCE', 'NARROWER_SCOPE', 'SUBSET', 'BROADER_SCOPE_CANDIDATE'))
def scan(path):
    require(sha(path.read_bytes()) == ZIP_SHA, 'unapproved archive')
    with zipfile.ZipFile(path) as z, tempfile.TemporaryDirectory() as td:
        j = lambda name: json.loads(z.read(name))
        names = z.namelist(); m = j('G04_App02_manifest.json')
        require(len(names) == len(set(names)) == 454 and z.testzip() is None, 'archive')
        require(set(m) == set(names)-{'G04_App02_manifest.json'} and all(sha(z.read(k)) == v for k,v in m.items()), 'manifest')
        lock = j('G04_entry_lock.json'); db = z.read('G04_research.sqlite')
        require(dg(lock) == LOCK_SHA and sha(db) == DB_SHA, 'frozen lock/db')
        p = Path(td)/'snapshot.sqlite'; p.write_bytes(db)
        with sqlite3.connect(p.as_uri()+'?mode=ro', uri=True) as c:
            c.row_factory = sqlite3.Row; c.execute('PRAGMA query_only=ON')
            require(c.execute('PRAGMA integrity_check').fetchone()[0] == 'ok' and not c.execute('PRAGMA foreign_key_check').fetchall(), 'SQLite integrity')
            get = lambda t: {x['id']:dict(x) for x in c.execute('select * from '+t+' order by id')}
            n,s,r = get('node'),get('source'),get('relation')
            require(len(n)==1110 and len(s)==1127 and len(r)==1034, 'denominators')
            require({k:dg(json.loads(v['payload'])) for k,v in n.items()} == lock['nodes'] == {k:v['node_hash'] for k,v in n.items()}, 'node identity')
            require({k:dg(json.loads(v['payload'])) for k,v in s.items()} == lock['sources'] == {k:v['source_hash'] for k,v in s.items()}, 'source identity')
            trace = {(x[0],x[1]) for x in c.execute('select node_id,source_id from node_source')}
            require(trace == {(k,t) for k,v in n.items() for t in json.loads(v['payload'])['source_ids']} and {a for a,b in trace}==set(n) and {b for a,b in trace}==set(s), 'source trace')
            original = {f'{f}:{i}':v for f in sorted(names) if f.startswith('G03_F') and f.endswith('_research_relations.json') for i,v in enumerate(j(f),1)}
            require(set(r)==set(lock['relation_ids'])==set(original) and all((v['from_node'],v['to_node'],v['relation_type'],v['reason'])==(original[k]['from'],original[k]['to'],original[k]['relation'],original[k]['reason']) for k,v in r.items()), 'relation identity')
            require(all(not v['canonical_admission'] and not v['formal_merge'] and not v['hard_dependency'] for v in n.values()) and all(not v['canonical_admission'] for v in s.values()) and all(not v['formal_merge'] and not v['hard_dependency'] for v in r.values()), 'no promotion')
            prov = {x[0]:x[1] for x in c.execute('select source_id,classification from provenance')}
            require(set(prov)=={k for k,v in s.items() if v['kind']=='GIU'}, 'provenance coverage')
            held = sorted(k for k,v in n.items() if v['route']=='DEFER_TEACHING_WITH_REASON')
            require(len(held)==13, 'retained holds')
        groups=collections.defaultdict(list)
        for k,v in r.items(): groups[(v['from_node'],v['to_node'],v['relation_type'])].append(k)
        duplicates=[{'from':a,'to':b,'type':t,'ids':ids} for (a,b,t),ids in sorted(groups.items()) if len(ids)>1]
        candidates=[k for k,v in r.items() if scope_candidate(v['relation_type'])]
        edits={}; example_flags={}; example_counts=collections.Counter()
        for k,v in s.items():
            if v['kind']!='EGP': continue
            q=json.loads(v['payload']); blocks=q['r07_record']['example_block_index']
            if q['changed_fields']: edits[k]=[x['field'] for x in q['changed_fields']]
            for x in blocks:
                example_counts[x['use_status']]+=1
                require(not x['teaching_admitted'], 'source example auto-admitted')
                if x['use_status']!='REFERENCE_ONLY': example_flags.setdefault(k,[]).append([x['block_index'],x['use_status']])
        limitations={k:v for k,v in prov.items() if v in ('ORIGIN_TYPE_UNCONFIRMED','TARGETED_TRANSCRIPT_RECONSTRUCTION_NOT_ORIGINAL_OCCURRENCE')}
        items=[x for f in ('G04_App01_items.json','G04_App02_items.json') for x in j(f)]
        refs={x['id']:x.get('target_node_ids',x.get('selected_node_ids',[])) for x in items}
        require(len(refs)==len(items) and all(set(v)<=set(n) for v in refs.values()) and all(not x['canonical_admission'] and x['learner_status']=='PROPOSED_NOT_RUN' for x in items), 'pilot item identity/guard')
        refnodes=set(t for v in refs.values() for t in v)
        blocked_nodes=set(held); limited_nodes={a for a,b in trace if b in limitations}
        overlay=j('G04_App02_skill_overlay.json')
        require(len(overlay)==len(n) and {x['node_id']:x['node_digest'] for x in overlay}==lock['nodes'], 'skill overlay identity')
        result={'decision':'EGP-GIU-MR-124','integrity':'PASS','archive_sha256':ZIP_SHA,'db_sha256':DB_SHA,'lock_digest':LOCK_SHA,'manifest_verified':len(m),'nodes':len(n),'sources':len(s),'relations':len(r),'source_links':len(trace),'source_kinds':dict(collections.Counter(v['kind'] for v in s.values())),'provenance_counts':dict(collections.Counter(prov.values())),'retained_holds':held,'self_relations':[k for k,v in r.items() if v['from_node']==v['to_node']],'duplicate_groups':duplicates,'scope_candidates':candidates,'edited_fields_by_source':edits,'example_counts':dict(example_counts),'example_flags':example_flags,'limited_origin_sources':limitations,'pilot_items':len(items),'pilot_ref_nodes':len(refnodes),'pilot_held_nodes':sorted(refnodes & blocked_nodes),'pilot_limited_origin_nodes':sorted(refnodes & limited_nodes),'pilot_items_with_limited_origin_refs':sorted(k for k,v in refs.items() if set(v)&limited_nodes),'pilot_audio_status':dict(collections.Counter(x.get('audio_status','NOT_APPLICABLE_OR_UNSPECIFIED') for x in items)),'skill_overlay_status':dict(collections.Counter(x['status'] for x in overlay)),'semantic_acceptance_new':0,'canonical_admission':False,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED'}
        require(sha(p.read_bytes())==DB_SHA,'snapshot changed')
        return result

if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('archive',type=Path); a.add_argument('output',type=Path); args=a.parse_args()
    require(args.archive.resolve()!=args.output.resolve(),'cannot overwrite input')
    result=scan(args.archive); args.output.write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
