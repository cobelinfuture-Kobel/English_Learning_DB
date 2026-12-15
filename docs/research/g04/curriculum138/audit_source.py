"""MR138 source integrity and reference-role audit; no semantic admission."""
import sys,json,hashlib,sqlite3,tempfile,zipfile,pathlib,collections

def main():
    archive=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); sha=lambda b:hashlib.sha256(b).hexdigest()
    assert sha(archive.read_bytes())=='012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a'
    with zipfile.ZipFile(archive) as z:
        assert len(z.namelist())==454 and z.testzip() is None
        raw=z.read('G04_research.sqlite')
    assert sha(raw)=='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'input.sqlite';p.write_bytes(raw)
        with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c:
            assert c.execute('pragma integrity_check').fetchone()==('ok',) and not c.execute('pragma foreign_key_check').fetchall()
            src={i:{'role':role,'payload':json.loads(payload),'hash':h} for i,role,payload,h in c.execute('select id,role,payload,source_hash from source')}
            routes=collections.defaultdict(set)
            for i,r in c.execute('select ns.source_id,n.route from node_source ns join node n on n.id=ns.node_id'): routes[i].add(r)
            def state(i):
                vals=routes[i]|{src[i]['role']}
                if 'DEFER_TEACHING_WITH_REASON' in vals or any('HOLD' in v for v in vals):return 'HOLD'
                if 'ANALYSIS_ONLY' in vals:return 'ANALYSIS_ONLY'
                if 'DEFER_SEQUENCE_WITH_REASON' in vals:return 'SEQUENCE_DEFERRED'
                return 'RESEARCH_REFERENCE'
            records=[]
            for i,s in src.items():
                if not i.startswith('EGP:'):continue
                d=s['payload'].get('effective_descriptor',{}); lev=d.get('level')
                if lev not in ('A1','A2'):continue
                gid=s['payload']['giu_ids']; assert all('GIU:'+g in src for g in gid)
                records.append({'row':int(i.split(':')[1]),'level':lev,'source_hash':s['hash'],'descriptor_sha256':sha(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()),'source_role':s['role'],'routes':sorted(routes[i]),'prior_mapping_code':s['payload'].get('prior_mapping_code'),'giu_refs':[{'id':g,'state':state('GIU:'+g),'source_role':src['GIU:'+g]['role'],'routes':sorted(routes['GIU:'+g])} for g in sorted(gid)]})
    records.sort(key=lambda r:r['row']);assert len(records)==374 and len({r['row'] for r in records})==374
    excluded={347,753,1220}; active=[r for r in records if r['row'] not in excluded];assert len(active)==371
    refs=[g for r in active for g in r['giu_refs']];counts=collections.Counter(g['state'] for g in refs)
    result={'status':'PASS_SOURCE_IDENTITY_ONLY','frozen_rows':374,'group_candidate_rows':371,'excluded_teaching_holds':sorted(excluded),'GIU_edges':len(refs),'GIU_state_counts':dict(counts),'rows_with_analysis_refs':sum(any(g['state']=='ANALYSIS_ONLY' for g in r['giu_refs']) for r in active),'rows_with_deferred_refs':sum(any(g['state']=='SEQUENCE_DEFERRED' for g in r['giu_refs']) for r in active),'records':records,'formal_admission':0,'semantic_dependency_validation':False}
    out.write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf8'); print(json.dumps({k:v for k,v in result.items() if k!='records'},sort_keys=True))
if __name__=='__main__':main()
