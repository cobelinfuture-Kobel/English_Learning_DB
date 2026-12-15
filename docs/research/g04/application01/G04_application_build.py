"""MR-100 research-only application pilot. Human/model-authored probe bank,
not an autonomous grammar generator, CEFR admission or learner assessment.
Usage: python G04_application_build.py ENTRY01.zip /path/to/assets output_dir
Requires openpyxl. The immutable Entry01 archive remains the source authority.
"""
import argparse, collections, hashlib, json, re, sqlite3, tempfile, zipfile
from pathlib import Path
import openpyxl
from G04_application_specs import CASES, TASKS, R_ANS, FACT_CUES, ANALYSIS_SUPPORT, CHUNK_SENSES, READING_PROBES
ENTRY_SHA='8d861e7c0f2860af07e4a3c51d18d794a408df16ecce52c951db61283c388845'
DB_SHA='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
LOCK_SHA='af73f725833b101c729c603daf90b28bc6bb57c82f1a9c13ab26e8eeecab91e9'
ASSETS={
'English Vocabulary Profile Online.xlsx':'5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15',
'NGSL+with+SFI+(31K).xlsx':'6d0da411fb88ee5577d11e72a368c717b9bce088590f6ae34e2d8d148afe6bf3',
'chunks.json':'2f606603d027d50bd6dd09cb8a6e20d6dbea91087a7a714062a3244d37e1341c',
'chunks_generator_safe.json':'601790d619f0951e9a29328f4ae177aa53ea8dba399e08771624d9adb026db02',
'chunk_equivalence_groups.json':'1df06a7af4d291b62c20e11af7a79e1e0dfef8ac968351a25b2a25ab299d0c0a',
'chunk_usage_class_mapping.json':'aee2db0790975da35ab2e56f63a749a4080100ddccda6454bf18969cc178f193'}
def sha(b):return hashlib.sha256(b).hexdigest()
def dg(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def req(x,m):
 if not x:raise ValueError(m)
def norm(s):return re.sub(r'[^\w\s]','',s.lower()).strip()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True),encoding='utf-8')
def sqlrows(c,q,a=()):return [dict(r) for r in c.execute(q,a)]
def get(c,k):
 r=c.execute('SELECT * FROM node WHERE id=?',(k,)).fetchone();req(r is not None,'unknown node '+k);return dict(r)
def build(entry,assets,out):
 out.mkdir(parents=True,exist_ok=True)
 req(sha(entry.read_bytes())==ENTRY_SHA,'entry archive identity')
 with zipfile.ZipFile(entry) as z:
  names=z.namelist();m=json.loads(z.read('G04_Entry01_manifest.json'));req(len(names)==len(set(names))==424 and z.testzip() is None,'archive integrity');req(set(m)==set(names)-{'G04_Entry01_manifest.json'} and all(sha(z.read(n))==v for n,v in m.items()),'entry manifest')
  lock=json.loads(z.read('G04_entry_lock.json'));req(dg(lock)==LOCK_SHA,'lock digest');dbbytes=z.read('G04_research.sqlite');req(sha(dbbytes)==DB_SHA,'db digest')
  # Existing original G03 guard; preserve its output and do not use it as an automatic handoff.
  guard={};exec(z.read('els_scope_guard.py'),guard);g=guard['audit'](json.loads(z.read('G03_ScopeFullFix_lock.json')),json.loads(z.read('G03_F27_F28_ledger.json')),json.loads(z.read('G03_GlobalClosure01_effective_nodes.json')),lock['scope_digest'],True);req(g['normalized']==1127 and not g['handoff_ready'],'G03 guard')
 for n,h in ASSETS.items():req(sha((assets/n).read_bytes())==h,'lexical authority changed: '+n)
 # Read the workbook rows directly by immutable row identity, not a model-estimated CEFR label.
 wanted={n for a in CASES for n in a['lex']}; evp={};w=openpyxl.load_workbook(assets/'English Vocabulary Profile Online.xlsx',read_only=True,data_only=True);s=w.worksheets[0];headers=None
 for i,r in enumerate(s.values,1):
  if i==1:headers=list(r)
  if i in wanted:
   req(r[2] in ('A1','A2'),'lexical reference outside bounded levels');evp[i]={'workbook_row':i,'sheet':s.title,'entry':dict(zip(headers,r)),'row_digest':dg(list(r))}
 w.close();req(set(evp)==wanted,'EVP reference missing')
 lemmas={v['entry']['Base Word'].lower() for v in evp.values()}; ng=collections.defaultdict(list);w=openpyxl.load_workbook(assets/'NGSL+with+SFI+(31K).xlsx',read_only=True,data_only=True);s=w.active
 for i,r in enumerate(s.values,1):
  if i>1 and isinstance(r[0],str) and r[0].lower() in lemmas:ng[r[0].lower()].append({'row':i,'lemma':r[0],'wordlist':r[1],'WL_SFI_Rank':r[2],'row_digest':dg(list(r))})
 w.close()
 # Existing chunks, canonical identities and class mappings are reference-only.
 raw={x['id']:x for x in json.loads((assets/'chunks.json').read_text())};safe={x['safe_id']:x for x in json.loads((assets/'chunks_generator_safe.json').read_text())};groups=json.loads((assets/'chunk_equivalence_groups.json').read_text());cl=json.loads((assets/'chunk_usage_class_mapping.json').read_text());chunkrefs={}
 for k in {k for a in CASES for k in a['chunks']}:
  x=safe[k];r=raw[x['canonical_chunk_id']];req(x['generator_allowed'] and x['is_canonical'] and x['level'] in ('A1','A2'),'unsafe chunk');req(x['normalized_chunk']==r['normalized_chunk'] and x['level']==r['level'],'canonical chunk mismatch');req(x['canonical_chunk_id'] in cl,'usage class missing');req(all(y in raw for y in x['equivalent_ids']),'missing equivalence identity');req((r['chunk'],r.get('guideword'))==CHUNK_SENSES[k],'chunk sense mismatch');chunkrefs[k]={'safe':x,'canonical':r,'usage_class_record':cl[x['canonical_chunk_id']],'equivalence_groups':[v for v in groups if v['canonical_id']==x['canonical_chunk_id']],'full_sense_coverage_claim':False}
 with tempfile.TemporaryDirectory() as td:
  p=Path(td)/'db.sqlite';p.write_bytes(dbbytes)
  with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c:
   c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON');req(c.execute('PRAGMA integrity_check').fetchone()[0]=='ok' and not c.execute('PRAGMA foreign_key_check').fetchall(),'db integrity');req(c.execute("select value from metadata where key='entry_lock_digest'").fetchone()[0]==LOCK_SHA,'db lock')
   nodes={r['id']:dict(r) for r in c.execute('SELECT * FROM node')};req(set(nodes)==set(lock['nodes']) and all(dg(json.loads(r['payload']))==lock['nodes'][k]==r['node_hash'] for k,r in nodes.items()),'node identity');req({r[0]:r[1] for r in c.execute('SELECT id,source_hash FROM source')}==lock['sources'],'source identity');req({r[0] for r in c.execute('SELECT id FROM relation')}==set(lock['relation_ids']),'relation identity')
   holds={r[0] for r in c.execute('SELECT id FROM deployment_holds')};req(len(holds)==13,'hold scope')
   def assemble(a):
    ids=['G03-'+k for k in a['core']+a['extension']];req(len(ids)==len(set(ids)) and ids,'duplicate/empty selection');req(set(a['core'])&set(a['extension'])==set(),'core overlap')
    result=[]
    for k in ids:
     n=get(c,k);req(k not in holds,'deployment hold: '+k);req(not (n['canonical_admission'] or n['formal_merge'] or n['hard_dependency']),'authority boundary');payload=json.loads(n['payload']);req(dg(payload)==lock['nodes'][k],'stale node');src=sqlrows(c,'SELECT * FROM source_trace WHERE node_id=? ORDER BY source_id',(k,));req({x['source_id'] for x in src}==set(payload['source_ids']) and all(x['source_hash']==lock['sources'][x['source_id']] for x in src),'source scope')
     result.append({'id':k,'role':'analysis_support' if k[4:] in ANALYSIS_SUPPORT else 'core' if k[4:] in a['core'] else 'extension','form':n['form'],'meaning_use':n['meaning_use'],'boundary':n['boundary'],'kind':n['kind'],'route':n['route'],'route_reason':n['route_reason'],'node_digest':n['node_hash'],'sources':src,'source_reverified':False,'canonical_admission':False,'sequence_validated':False})
    req(all(k in evp for k in a['lex']),'unknown EVP row');req(all(k in chunkrefs for k in a['chunks']),'unknown chunk identity');req(a['chunks']==next((x['chunks'] for x in CASES if x['id']==a['id']),None),'chunk identity not authorized for case')
    edges=[dict(r) for r in c.execute('SELECT id,from_node,to_node,relation_type,reason FROM relation ORDER BY id') if r['from_node'] in ids and r['to_node'] in ids]
    supports=[dict(r) for r in c.execute('SELECT node_id,ordinal,target_node,facet FROM reuse_support ORDER BY node_id,ordinal') if r['node_id'] in ids and r['target_node'] in ids]
    return {'case_id':a['id'],'title':a['title'],'core_ids':['G03-'+k for k in a['core']],'extension_ids':['G03-'+k for k in a['extension']],'nodes':result,'existing_relation_refs':edges,'existing_reuse_supports':supports,'selected_evp_rows':a['lex'],'selected_chunk_ids':a['chunks'],'target':a['target'],'scope':'RESEARCH_ONLY','generation_method':'MODEL_AUTHORED_BOUNDED_SCENARIO_PLAN_WITH_DB_RETRIEVAL','level_validated':False,'new_hard_dependencies':False,'canonical_admission':False}
   contexts={a['id']:assemble(a) for a in CASES};ctxhash={k:dg(v) for k,v in contexts.items()};items=[];neg=[]
   for a in CASES:
    k=a['id'];context=contexts[k]
    for i,v in enumerate(a['variants']):
     # Authoring is deliberately bounded: no invented grammar rules derived from IDs.
     # Materialize only after the exact target records are retrieved from SQLite.
     req(len(v)==12 and v[9]!=v[10] and v[11],'invalid scenario plan')
     common={'case_id':k,'variant':i+1,'variant_role':'initial_context' if i==0 else 'changed_context_transfer_probe','context_digest':ctxhash[k],'selected_node_ids':[n['id'] for n in context['nodes']],'research_only':True,'canonical_admission':False,'learner_status':'PROPOSED_NOT_RUN','full_cefr_validation':False,'full_lexical_coverage':False}
     L={'skill':'L','script':v[4],'prompt':v[5],'reference_answer':v[6],'audio_status':'NOT_RENDERED_OR_VERIFIED','answer_mode':'BOUNDED_REFERENCE','accepted_literal_examples':[v[6]]}
     # Speaking uses an initial fact card and then a no-sentence-starter repeat, not a live speech score.
     S={'skill':'S','prompt':TASKS[k][0],'guided_fact_card':v[0]+' / '+FACT_CUES[k][i],'reduced_support':'Repeat the response using the same facts without the example sentence.','reference_answer':v[11],'answer_mode':'OPEN_RESPONSE_RUBRIC','audio_status':'NOT_RECORDED','rubric':[a['target'],'retain the stated scenario facts','accept grammatical and semantically equivalent alternatives'],'automated_open_response_pass':False}
     rq,ra,rwrong=READING_PROBES[k][i]
     R={'skill':'R','passage':v[4],'prompt':rq,'reference_answer':ra,'answer_mode':'BOUNDED_REFERENCE','accepted_literal_examples':[ra]}
     W={'skill':'W','prompt':TASKS[k][1],'fact_card':v[0]+' / '+FACT_CUES[k][i],'reference_answer':v[11],'diagnosis_probe':v[9],'diagnosis_reference':v[10],'answer_mode':'OPEN_RESPONSE_RUBRIC','rubric':[a['target'],'preserve meaning and reference','check spelling, punctuation, coherence and naturalness'],'automated_open_response_pass':False}
     for data in (L,S,R,W):items.append(common|data|{'id':f'{k}-V{i+1}-{data["skill"]}'})
     neg.append({'case_id':k,'variant':i+1,'incorrect_example':v[9],'correction':v[10],'scope':a['target'],'review_type':'MODEL_AUTHORED_CONTRAST_NOT_LEARNER_DATA'})
   # Closed response smoke test ONLY; open response is never marked correct by string comparison.
   def score(item,answer):
    req(item['answer_mode']=='BOUNDED_REFERENCE','no automated open-response grading');return norm(answer) in {norm(x) for x in item['accepted_literal_examples']}
   # Explicit false alternatives: facts or yes/no contrasts, not a generic random-string failure.
   wrong_L={'P01':['At home.','At home.'],'P02':['A newspaper.','A newspaper.'],'P03':['Sleeping.','Sleeping.'],'P04':['No, he has not.','No, she has not.'],'P05':['On Tuesday.','On Tuesday.'],'P06':['Five.','Five.'],'P07':['The blue bag.','The black bag.'],'P08':['Ben.','Lucy.'],'P09':['Twenty minutes.','Twenty minutes.'],'P10':['His shoes.','Her shoes.'],'P11':['A coat.','A coat.']}
   wrong_R={'P01':['Ben only.','Mia only.'],'P02':['A regular habit.','A regular habit.'],'P03':['Yes.','Yes.'],'P04':['Yes.','Yes.'],'P05':['Yes.','Yes.'],'P06':['Yes.','Yes.'],'P07':['The blue bag.','The black bag.'],'P08':['Yes.','Yes.'],'P09':['Yes.','Yes.'],'P10':['After the particle.','After the particle.'],'P11':['Yes.','Yes.']}
   tests=[]
   for x in items:
    if x['skill'] in ('L','R'):
     wrong=wrong_L[x['case_id']][x['variant']-1] if x['skill']=='L' else READING_PROBES[x['case_id']][x['variant']-1][2];req(score(x,x['reference_answer']) and not score(x,wrong),'closed-response case');tests.append({'id':x['id'],'reference_accepted':True,'contrast_answer':wrong,'contrast_rejected':True,'scope':'LITERAL_SMOKE_TEST_ONLY'})
   negatives=[]
   def reject(label,fn):
    try:fn()
    except (ValueError,KeyError,sqlite3.OperationalError):negatives.append(label)
    else:raise AssertionError('unexpected acceptance '+label)
   seed=CASES[0];reject('missing node',lambda:assemble(seed|{'extension':['UNKNOWN']}));reject('duplicate node',lambda:assemble(seed|{'extension':seed['core']}));reject('held 347',lambda:assemble(seed|{'extension':['EGP-347']}));reject('held 753',lambda:assemble(seed|{'extension':['EGP-753']}));reject('held 1220',lambda:assemble(seed|{'extension':['EGP-1220']}));reject('preview or unverified speech',lambda:assemble(seed|{'extension':[next(k[4:] for k in sorted(holds) if 'EGP-' not in k)]}));reject('unbound lexical identity',lambda:assemble(seed|{'lex':[0]}));reject('unbound chunk identity',lambda:assemble(seed|{'chunks':['UNKNOWN']}));reject('wrong chunk sense FLY instead of REMOVE',lambda:req((raw[safe['SAFE_CHUNK_003030']['canonical_chunk_id']]['chunk'],raw[safe['SAFE_CHUNK_003030']['canonical_chunk_id']].get('guideword'))==CHUNK_SENSES['SAFE_CHUNK_003111'],'chunk sense mismatch'));reject('wrong valid chunk in case',lambda:assemble(CASES[0]|{'chunks':['SAFE_CHUNK_003111']}));reject('grade open speaking response',lambda:score(next(x for x in items if x['skill']=='S'),'yes'));reject('write original research db',lambda:c.execute('delete from node'))
   # Keep every record's research/skill disposition, never infer four-skill mastery from form text.
   usage=collections.defaultdict(list)
   for k,ctx in contexts.items():
    for n in ctx['nodes']:usage[n['id']].append({'case':k,'role':n['role'],'evidence':'CASE_LEVEL_CONTEXT_NOT_NODE_LEVEL_SKILL_ACCEPTANCE'})
   skillrows=[]
   for k,n in nodes.items():
    if k in holds:status='HOLD_RETAINED';why=n['route_reason']
    elif n['route']=='ANALYSIS_ONLY':status='ANALYSIS_SUPPORT_ONLY';why='Not an independent production capability; '+n['boundary']
    elif k in usage:status='CONTEXT_PROBED_NOT_FULLY_VALIDATED';why='Selected scope only: '+n['boundary']
    else:status='SKILL_APPLICABILITY_PENDING';why='Existing form/use/boundary preserved; no case-level application test in this batch. '+n['boundary']
    skillrows.append({'node_id':k,'node_digest':n['node_hash'],'status':status,'reason':why,'case_links':usage[k],'skill_status':{s:'NOT_INDIVIDUALLY_VALIDATED' for s in 'LSRW'},'canonical_admission':False})
   req(len(skillrows)==len({x['node_id'] for x in skillrows})==1110,'disposition coverage')
   # All relation identities retained and routing only, no semantic equivalence or validated prerequisite.
   relrows=[]
   for r in c.execute('SELECT id,from_node,to_node,relation_type,reason,hard_dependency,formal_merge FROM relation ORDER BY id'):
    x=dict(r);req(x['from_node'] in nodes and x['to_node'] in nodes and not x['hard_dependency'] and not x['formal_merge'],'relation boundary');x['used_in_case_ids']=[k for k,v in contexts.items() if any(e['id']==x['id'] for e in v['existing_relation_refs'])];x['semantic_acceptance']='NOT_INDIVIDUALLY_VALIDATED';relrows.append(x)
   supports=sqlrows(c,'SELECT node_id,ordinal,target_node,facet FROM reuse_support ORDER BY node_id,ordinal');req(len(supports)==51,'reuse support count')
   families=sorted({s['family_id'] for ctx in contexts.values() for n in ctx['nodes'] for s in n['sources'] if s['family_id']})
   req(sha(p.read_bytes())==DB_SHA,'original snapshot mutated')
   counts={'case_count':len(contexts),'scenario_variants':sum(len(a['variants']) for a in CASES),'items':len(items),'items_per_skill':dict(collections.Counter(x['skill'] for x in items)),'case_node_ids':sum(bool(v) for v in usage.values()),'case_sources':len({s['source_id'] for ctx in contexts.values() for n in ctx['nodes'] for s in n['sources']}),'case_families':families,'relation_inventory':len(relrows),'relations_in_selected_contexts':sum(bool(x['used_in_case_ids']) for x in relrows),'reuse_support_inventory':len(supports),'skill_dispositions':dict(collections.Counter(x['status'] for x in skillrows)),'selected_evp_rows':len(evp),'ngsl_lemma_matches':sum(bool(ng.get(k)) for k in lemmas),'ngsl_lemma_queries':len(lemmas),'selected_chunks':len(chunkrefs),'contrast_proposals':len(neg),'closed_answer_smoke_tests':len(tests),'guard_negative_tests':len(negatives)}
 for name,data in [('G04_App01_contexts.json',contexts),('G04_App01_items.json',items),('G04_App01_skill_dispositions.json',skillrows),('G04_App01_relation_inventory.json',relrows),('G04_App01_lexical_bridge.json',{'authority_hashes':ASSETS,'evp_rows':evp,'ngsl_lemma_matches':ng,'chunk_refs':chunkrefs,'limitations':'Selected sense/lemma references only; no full lexical coverage or frequency proof.'}),('G04_App01_contrasts.json',neg),('G04_App01_smoke_tests.json',tests)]:dump(out/name,data)
 audit={'status':'G04_APPLICATION01_BOUNDED_PILOT_MATERIALIZED','entry_lock_digest':LOCK_SHA,'original_db_sha256':DB_SHA,'original_guard':g,'counts':counts,'guard_negative_names':negatives,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED','canonical_admission':False,'independent_validation':False,'audio_verified':False,'learner_assessments_executed':0,'new_model_supplements':0,'cumulative_model_supplements':4,'semantic_review_status':'MODEL_AUTHORED_AND_READBACK_NOT_INDEPENDENT','next':'G04_FacetRelationshipAndApplicationCoverageGapResolution'};dump(out/'G04_App01_audit.json',audit);print(json.dumps(audit,ensure_ascii=False,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('entry',type=Path);p.add_argument('assets',type=Path);p.add_argument('out',type=Path);a=p.parse_args();build(a.entry,a.assets,a.out)
