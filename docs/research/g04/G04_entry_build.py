"""Build a research-only SQLite snapshot from the explicitly approved MR-098 package."""
import argparse, collections, hashlib, json, sqlite3, zipfile, copy
from pathlib import Path
from G04_research_query import query
BASE_SHA='6f6b460879c0fa2c6cabe483873a6f73601f91419a3227484b10f8c5606b1461'
SCOPE_SHA='6ed7b31f7e0bc9d6b9d6cd67023e6e261c4ac82a1cb94b7d59a379a874dacf1a'
APPROVAL='MR-098 scoped research handoff; user 2026-12-14 13:03 Asia/Taipei: 核准, 下一輪'
def dump(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def sha(b):return hashlib.sha256(b).hexdigest()
def dg(x):return sha(dump(x).encode())
def req(x,m):
    if not x:raise ValueError(m)
def idx(xs,key):
    d={x[key]:x for x in xs};req(len(xs)==len(d),'duplicate '+key);return d

def build(base,out):
    out.mkdir(parents=True,exist_ok=True)
    req(sha(base.read_bytes())==BASE_SHA,'unapproved upstream archive')
    z=zipfile.ZipFile(base); names=z.namelist(); j=lambda n:json.loads(z.read(n)); m=j('G03_GlobalClosure02_manifest.json')
    req(len(names)==len(set(names))==412 and z.testzip() is None,'upstream archive')
    req(set(m)==set(names)-{'G03_GlobalClosure02_manifest.json'} and all(sha(z.read(n))==h for n,h in m.items()),'manifest')
    lock=j('G03_ScopeFullFix_lock.json'); L=j('G03_F27_F28_ledger.json'); N=j('G03_GlobalClosure01_effective_nodes.json'); B=idx(lock['sources'],'id'); D=idx(N,'id'); LD=idx(L,'id'); A=j('eligibility_reconciliation.json'); S={'GIU:'+x['id']:x for x in A['giu']}|{'EGP:'+str(x['row']):x for x in A['egp']}
    g={};exec(z.read('els_scope_guard.py'),g); G=g['audit'](lock,L,N,SCOPE_SHA,True);req(G['normalized']==1127 and G['research_candidate_count']==1110 and not G['handoff_ready'],'G03 guard')
    req(all(dg(S[k])==v['source_hash'] for k,v in B.items()),'source bytes')
    R=idx(j('G03_GlobalClosure02_research_routes.json'),'node'); Q=idx(j('G03_GlobalQA11_node_audit.json'),'node'); P=idx(j('G03_F09_F10_provenance_overlay.json'),'giu_id'); SP=idx(j('G03_GlobalClosure02_spiral_effective_content.json'),'source_id'); PR=idx(j('G03_GlobalClosure02_prerequisite_dispositions.json'),'row'); M=idx(j('G03_F27_F28_model_supplement_registry.json')['candidates'],'id'); E=j('G03_GlobalClosure02_spiral_evidence.json');
    req(set(R)==set(Q)==set(D),'route/review coverage'); req(set(P)=={k[4:] for k in B if k.startswith('GIU:')},'provenance coverage');req(set(SP)=={k for k,b in B.items() if b.get('spiral')} and set(PR)=={x['row'] for x in SP.values()},'spiral identity');req(len(M)==4,'model candidates')
    sr={}
    for k,r in R.items():
        req(r['node_digest']==dg(D[k]) and {x['source'] for x in r['source_routes']}==set(D[k]['source_ids']),'route identity/digest')
        for s in r['source_routes']:
            req(s['source'] not in sr,'duplicate source route');sr[s['source']]=s
    req(set(sr)==set(B),'source route coverage')
    req(all(p['source_hash']==B['GIU:'+k]['source_hash'] and p['original_source_reverified'] is False for k,p in P.items()),'provenance hashes');req(sum(x['origin_classification']=='ORIGIN_TYPE_UNCONFIRMED' for x in P.values())==370,'origin boundary')
    req({x['row'] for x in SP.values() if x['content_status']=='SOURCE_OR_PREREQUISITE_HOLD'}=={347,753,1220},'hold identity')
    for k,x in SP.items():req(x['node_digest']==dg(D[x['node']]) and x['source_hash']==B[k]['source_hash'] and x['learner_assessment_status']=='PROPOSED_NOT_RUN' and not x['canonical_admission'] and not x['hard_dependency'] and k in D[x['node']]['source_ids'],'spiral integrity')
    relfiles=sorted(n for n in names if n.startswith('G03_F') and n.endswith('_research_relations.json')); rel=[(f,i,x) for f in relfiles for i,x in enumerate(j(f),1)];req(len(rel)==1034 and all(x['from'] in D and x['to'] in D and not x['formal_merge'] and not x['hard_dependency'] and not x['canonical_admission'] for _,_,x in rel),'relation scope')
    repairs=j('G03_GlobalClosure01_repair_overlay.json');oldrep=j('G03_GlobalQA02_reuse_repair_overlay.json'); old981=j('G03_GlobalQA02_egp981_repair.json');req(len(repairs)==11 and len(oldrep)==15 and all(dg(D[x['node']])==x['after_digest'] for x in repairs),'repair digest');req(all(D[x['node']]['reuse_supports']==x['reuse_supports'] for x in oldrep),'prior reuse');req(all(D[old981['node']][k]==old981[k] for k in ('form','meaning_use','boundary')),'prior 981')
    evidence_files=['G03_GlobalQA01_exact_form_review.json','G03_GlobalQA01_nonexact_retrieval_queue.json','G03_GlobalQA01_reuse_review.json','G03_GlobalQA01_shared_review.json','G03_GlobalClosure01_six_targeted_cases.json','G03_GlobalClosure01_repair_overlay.json','G03_GlobalQA02_reuse_repair_overlay.json','G03_GlobalQA02_egp981_repair.json','G03_GlobalClosure02_spiral_evidence.json','G03_GlobalClosure02_exit_recommendation.json','G03_F27_F28_model_supplement_registry.json','G03_F23_F24_MR082_policy.json']
    input_files=['G03_ScopeFullFix_lock.json','G03_F27_F28_ledger.json','G03_GlobalClosure01_effective_nodes.json','eligibility_reconciliation.json','G03_GlobalClosure02_research_routes.json','G03_GlobalQA11_node_audit.json','G03_F09_F10_provenance_overlay.json','G03_GlobalClosure02_spiral_effective_content.json','G03_GlobalClosure02_prerequisite_dispositions.json','els_scope_guard.py']+relfiles+evidence_files
    entry={'stage':'G04','version':'G04-ENTRY01','approval':APPROVAL,'accepted_G03':'PASS_SCOPED_RESEARCH_DISPOSITIONS_WITH_RETAINED_LIMITS','upstream_sha256':BASE_SHA,'scope_digest':SCOPE_SHA,'input_file_hashes':{n:sha(z.read(n)) for n in sorted(set(input_files))},'sources':{k:v['source_hash'] for k,v in B.items()},'nodes':{k:dg(v) for k,v in D.items()},'relation_ids':[f'{f}:{i}' for f,i,x in rel],'spiral_ids':sorted(SP),'supplement_ids':sorted(M),'limitations':j('G03_GlobalClosure02_exit_recommendation.json')['unresolved_teaching'],'G04_research_entry_authorized':True,'G05_handoff':False,'canonical_admission':False,'formal_merge':False,'hard_dependency':False}
    (out/'G04_entry_lock.json').write_text(json.dumps(entry,ensure_ascii=False,indent=2,sort_keys=True),encoding='utf-8')
    db=out/'G04_research.sqlite';req(not db.exists(),'output database already exists; use a fresh output folder')
    c=sqlite3.connect(db); c.execute('PRAGMA foreign_keys=ON'); c.executescript(Path(__file__).with_name('G04_research_schema.sql').read_text());
    ins=lambda t,vals:c.execute('INSERT INTO '+t+' VALUES ('+','.join('?' for _ in vals)+')',vals)
    for k,v in {'entry_lock_digest':dg(entry),'upstream_sha256':BASE_SHA,'approval':APPROVAL,'G03_guard':dump(G),'scope':'RESEARCH_ONLY','G05_handoff':'LOCKED'}.items():ins('metadata',(k,v))
    for f in A['families']:ins('family',(f['id'],f['label'],dump(f)))
    for k,b in B.items():
        s=S[k]; route=sr[k];ins('source',(k,b['kind'],b.get('family'),b['source_hash'],s.get('level'),LD[k]['status'],route['closure02_disposition'],route['closure02_reason'],dump(s),dump(LD[k]),0))
    for k,n in D.items():
        r=R[k];ins('node',(k,n['kind'],n['form'],n['meaning_use'],n['boundary'],dg(n),r['closure02_disposition'],r['closure02_reason'],dump(n),0,0,0))
        for s in n['source_ids']:ins('node_source',(k,s))
        ins('review',(k,dump(Q[k])));ins('route',(k,dump(r)))
    for k,p in P.items():ins('provenance',('GIU:'+k,p['origin_classification'],dump(p)))
    for f,i,x in rel:ins('relation',(f'{f}:{i}',x['from'],x['to'],x['relation'],x['reason'],dump(x),0,0))
    for k,n in D.items():
        for i,s in enumerate(n.get('reuse_supports',[]),1):
            req(s['target'] in D and set(s['target_source_ids'])<=set(D[s['target']]['source_ids']),'reuse target');ins('reuse_support',(k,i,s['target'],s['facet'],dump(s)))
    for k,x in SP.items():ins('spiral',(k,x['node'],x['content_status'],x['learner_assessment_status'],dump(x)));ins('prerequisite_research',(k,dump(PR[x['row']])))
    for k,x in M.items():
        req(not x['canonical_admission'] and not x['formal_merge'] and not x['hard_dependency'] and x['corpus_observations'] is None and x['learner_observations'] is None,'supplement limits');ins('supplement',(k,x['evidence_origin'],dump(x),0))
        for v in x['related_nodes']:ins('supplement_node',(k,v))
        for v in x['related_source_ids']:ins('supplement_source',(k,v))
    lex={}
    for ev in E:
        for x in ev['evp_rows']:
            i=x['workbook_row'];req(dg(x['entry'])==x['row_digest'],'EVP row digest');req(i not in lex or lex[i]==x,'conflicting lexical identity');lex[i]=x
    for i,x in lex.items():ins('lexical_reference',(i,x['row_digest'],dump(x)))
    for ev in E:
        for x in ev['evp_rows']:ins('spiral_lexical',(ev['source_id'],x['workbook_row']))
    for f in evidence_files:
        v=j(f)
        for i,x in enumerate(v if isinstance(v,list) else [v],1):ins('research_record',(f,i,dump(x)))
    c.commit()
    # Full typed round trip, including exact payload and link membership, not just counts.
    def verify():
        req(c.execute('PRAGMA integrity_check').fetchall()==[('ok',)] and not c.execute('PRAGMA foreign_key_check').fetchall(),'SQLite integrity')
        req({k:(h,json.loads(p),json.loads(l)) for k,h,p,l in c.execute('SELECT id,source_hash,payload,ledger FROM source')}=={k:(v['source_hash'],S[k],LD[k]) for k,v in B.items()},'source roundtrip')
        req({k:(h,json.loads(p)) for k,h,p in c.execute('SELECT id,node_hash,payload FROM node')}=={k:(dg(v),v) for k,v in D.items()},'node roundtrip')
        req(set(c.execute('SELECT node_id,source_id FROM node_source'))=={(k,s) for k,n in D.items() for s in n['source_ids']},'link roundtrip')
        req({k:json.loads(p) for k,p in c.execute('SELECT id,payload FROM relation')}=={f'{f}:{i}':x for f,i,x in rel},'relation roundtrip')
        for tab,key,data in [('route','node_id',R),('review','node_id',Q),('spiral','source_id',SP),('prerequisite_research','source_id',{k:PR[x['row']] for k,x in SP.items()}),('provenance','source_id',{'GIU:'+k:v for k,v in P.items()}),('supplement','id',M),('lexical_reference','workbook_row',lex)]:req({k:json.loads(p) for k,p in c.execute(f'SELECT {key},payload FROM {tab}')}==data,tab+' roundtrip')
        req(set(c.execute('SELECT id FROM deployment_holds'))=={(k,) for k,x in R.items() if x['closure02_disposition']=='DEFER_TEACHING_WITH_REASON'},'hold view')
        req(set(c.execute("SELECT source_id FROM spiral WHERE status='SOURCE_OR_PREREQUISITE_HOLD'"))=={('EGP:347',),('EGP:753',),('EGP:1220',)},'spiral holds')
        req(not c.execute('SELECT 1 FROM node WHERE canonical_admission OR formal_merge OR hard_dependency').fetchone(),'no admission')
        req(not c.execute('SELECT 1 FROM source WHERE canonical_admission').fetchone(),'no source admission')
    verify(); negatives=[]
    def reject(name,sql,args=(),check=False):
        c.execute('SAVEPOINT test')
        try:
            c.execute(sql,args)
            if check:verify()
        except (sqlite3.IntegrityError,ValueError):negatives.append(name)
        else:raise AssertionError('negative accepted: '+name)
        finally:c.execute('ROLLBACK TO test');c.execute('RELEASE test')
    k=next(iter(D)); sid=next(iter(B)); r=rel[0];
    reject('duplicate node','INSERT INTO node SELECT * FROM node WHERE id=?',(k,));reject('unknown endpoint','INSERT INTO node_source VALUES (?,?)',(k,'UNKNOWN'));reject('canonical admission','UPDATE node SET canonical_admission=1 WHERE id=?',(k,));reject('formal merge','UPDATE node SET formal_merge=1 WHERE id=?',(k,));reject('hard prerequisite','UPDATE node SET hard_dependency=1 WHERE id=?',(k,));reject('false learner PASS',"UPDATE spiral SET learner_status='PASS' WHERE source_id='EGP:347'");reject('removed source link','DELETE FROM node_source WHERE node_id=?',(k,),True);reject('changed source hash','UPDATE source SET source_hash=? WHERE id=?',('0'*64,sid),True);reject('lost provenance','DELETE FROM provenance WHERE source_id=(SELECT source_id FROM provenance LIMIT 1)',(),True);reject('lost HOLD',"UPDATE spiral SET status='CONTENT_REVISED_MODEL_CHECKED' WHERE source_id='EGP:347'",(),True);reject('missing relation','DELETE FROM relation WHERE id=?',(f'{r[0]}:{r[1]}',),True);reject('missing route','DELETE FROM route WHERE node_id=?',(k,),True)
    verify(); c.close()
    # Actual read-only consumer checks with stable identities and a held record.
    req(query(db,'node','G03-EGP-981')['node']['id']=='G03-EGP-981','query node');req(query(db,'source','EGP:115')['nodes'],'query source');req(len(query(db,'holds'))==13,'holds query');req(any(x['id']=='G03-F09F10-WH_NEG' for x in query(db,'search','negative finite BE')),'search repaired form')
    with sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True) as ro:
        try:ro.execute('DELETE FROM node')
        except sqlite3.OperationalError:negatives.append('read-only write refused')
        else:raise AssertionError('read-only write accepted')
    counts=query(db,'stats');counts.update(families=len(A['families']),routes=len(R),reviews=len(Q),prerequisite_dispositions=len(PR),holds=len(query(db,'holds')),unknown_origin=370,reuse_supports=sum(len(n.get('reuse_supports',[])) for n in N),lexical_links=sum(len(e['evp_rows']) for e in E))
    audit={'status':'G04_ENTRY01_RESEARCH_DATABASE_BASELINE_BUILT','entry_lock_digest':dg(entry),'original_guard':G,'counts':counts,'negatives_rejected':negatives,'db_sha256':sha(db.read_bytes()),'db_size':db.stat().st_size,'G03_scoped_exit_accepted':True,'G04_entry_authorized':True,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED','canonical_admission':False,'formal_merge':False,'hard_dependency':False,'new_model_supplement':0,'cumulative_model_supplement':4,'real_learner_assessments_executed':0,'independent_validation':False,'next':'G04_GlobalResearchIdentityFacetAndRelationshipAcceptance'}
    (out/'G04_entry_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    (out/'G04_model_supplement_notice.json').write_text(json.dumps({'new':0,'modified':0,'expanded':0,'cumulative':4,'reason':'Database materialization only; no new linguistic knowledge','canonical_admission':False,'corpus_frequency':None,'learning_effectiveness':None},indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('out',type=Path);a=p.parse_args();build(a.base,a.out)
