"""MR130R1: research candidate retrieval/disposition, not semantic admission."""
import collections as C, hashlib, json, sqlite3, tempfile, zipfile, sys
from pathlib import Path
import openpyxl
H={'English Grammar Profile Online.xlsx':'2d3f59db3192e322fc2308cae780ac389e1cf72f95c4cbdeaa087598a08bef36','English Vocabulary Profile Online.xlsx':'5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15','chunks.json':'2f606603d027d50bd6dd09cb8a6e20d6dbea91087a7a714062a3244d37e1341c','chunks_generator_safe.json':'601790d619f0951e9a29328f4ae177aa53ea8dba399e08771624d9adb026db02','ELS_R06_G04_Application02.zip':'012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a'}
HOLD={286,287,359,436,437,489,491,970,1024,1196}
# Topic route = retrieval context, not assertion that every sense is required for an outcome.
TOP={'animals':[1,5,7,11,22],'arts and media':[5,7,12,13,19],'body and health':[1,3,11,16,17],'clothes':[1,5,11,17,18],'communication':[3,6,15,16,17,20,23,30],'describing things':[1,5,11,22,27,28],'education':[2,4,5,9,13,21],'food and drink':[3,5,13,17,18,19],'homes and buildings':[1,5,11,16,22],'money':[2,3,18],'natural world':[1,5,7,11,12],'people: actions':[4,8,12,13,14,24],'people: appearance':[1,10,11,22],'people: personality':[10,11,13,19,22],'relationships':[10,15,16,23],'shopping':[3,5,17,18,19],'technology':[5,7,9,16,23],'travel':[2,9,13,16,18,25],'work':[10,13,16,21]}
# Model-reviewed group assignment for all originally missing Topic rows; IDs are Excel physical rows.
GROUPS={
 'number_quantity':([2,11,18,28],'17 26 27 30 31 34 36 37 49 50 62 68 70 71 75 76 80 88 93 98 99 100 4871 5650 7185 4888 7192 8064 10872 10877 10947 10956'),
 'time_calendar':([2,9,13,25,28],'994 1033 1037 1040 1650 1654 2502 2504 2654 2679 3406 4114 4173 4179 5610 5622 5623 5708 5709 5710 5714 5720 5723 5728 5730 5733 5734 5736 5737 6261 6262 6277 6359 6371 6380 7415 8086 8981 8986 9003 9582 9656 9664 9665 10176 10177 10179 10187 10195 10197 10230 10231 10240 10248 10764 10769 10770 10784 10795 10886 10898 10902 10911 10948 10990 11000 11006 11091 11155 11242 11267 11277 13100 13415 13792 13793 13915 13961 14488'),
 'personal_identity':([10,16,21,27],'974 1034 2343 2447 2478 5519 5801 5802 5860 6394 6396 6397 7212 7407 8737 10075 10167 11809 11876 12219'),
 'places_and_objects':([1,5,9,11,16,22],'914 977 982 989 4011 4113 4188 4866 5553 5614 5615 5735 7380 7382 8126 8755 8910 8931 8983 9668 9669 10242 10774 10786 10899 11001 14105 14659 15185 15190'),
 'transaction_food':([3,13,17,18],'1145 1610 2485 2729 2878 2908 2912 3263 4272 4273 4289 5827 7305 7540 7960 8741 8823 8902 10108 13464'),
 'activity_event':([4,8,12,13,14,24],'1080 2499 2557 2598 2699 2720 2883 2904 2909 4216 5850 7536 7545 7546 7569 9038 9042 9059 9172 9186 9193 9194 10309 10328 10344'),
 'description_evaluation':([1,11,19,22,28],'1514 1577 1677 3311 3362 3389 4319 4759 4767 4806 4815 4831 4851 4863 6321 6322 7260 7857 7959 8018 8028 8048 9557 9561 9581 9595 9641 10757 10782 11191 13891 15593'),
 'communication_repair':([2,6,15,16,20,23,30],'1629 2552 2573 2625 5846 7544 7563 9085 10330 10346 10900'),
 'grammar_function':([16,27,28,29],'95 1622 1646 6367 6368 10771 10789 10862 10863 10864 10865 10875 10879 10884 10927 10928 10945 10987 10988 10989 11011 11012 11016 11020 11061 11064 11083 11097 11098 11104 11141 11175 11176 11177 11178 11179 11184 11186 11193 11197 11198 11204 11208 11240 11241 11243 11244 11247 11252 11255 11281 11291 11292 11294 11302 11308 15613')}
# Explicit phrase-function candidates for all 76 safe-layer records, by stable ID suffix.
CH={ 'objects':[ [1,5,11,22], '3 30 75 78 82 119 2532 3246'], 'evaluation':[[6,11,19,20,28,30],'26 141 1418 1436 2122 2142 2367 2946 3328 3344 3349 3482'], 'transactions':[[3,6,17,18,19],'37 54 776 2099 2105 2197 2552 3345 3346'], 'greetings':[[6,15,23,30],'145 146 147 148 161 917 1448 1454 1923 2067 2924 2925 2933'], 'identity':[[10,16,21],'645 703 986 1015 2145 3385'], 'time':[[2,9,13,25,28],'1790 2002 2302 2303 2382 2410 2765'], 'activity':[[4,12,13,14,19,24],'964 1440 1507 1519 1585 1597 1598 2036 2450 2571 2831 3368'], 'location':[[1,11,16,22,28],'391 2482 2857 3244'], 'discourse_quantity':[[7,24,27,28],'350 771 2137 2138 3490']}
# Candidate grammar focus routes: each EGP descriptor remains distinct; no level change.
EG={ 'description':[[1,5,10,11,22,28],'3 35 44 48 52 86 112 127'], 'adverb_time':[[2,9,13,24,25,28],'81 87 117 121 124 128 131 143'], 'adverb_place':[[1,11,16,22,28],'82 118 136'], 'adverb_degree':[[11,13,19,28],'84 130 972'], 'connected_clauses':[[7,8,14,24,28],'172 173 241 285 288 289 291 304'], 'clause_statement':[[10,11,13,22,27,29],'179 181 182 183'], 'question':[[3,6,16,17,18,20,29],'206 1023 1027 1133'], 'noun_phrase':[[1,5,10,11,22,27],'311 312 313 318 327 329 346 357 749 750 751 752 777 778 781 787 798 801 802 803 804'], 'time_location':[[1,2,9,11,16,22,25,28],'314 315 328 938 940'], 'modality':[[3,13,17,19,29],'488 490 493 496 497 657 661 670 671 672 724 1184'], 'negation':[[3,13,16,17,19,29],'718 719 969'], 'past':[[8,14,24,29],'887 889'], 'present':[[12,13,22,24,29],'953 956 971 1182'], 'reference':[[8,10,16,22,24,27],'1025 1028 1029 1030 1084 1086'], 'verb_complement':[[10,11,13,17,19,22,27,29],'1169 1186 1188 1192 1197 1212 1214 1216']}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ids(s):return [f'MR130-A1-{i:03d}' for i in s]
def run(root):
 assert all(sha(root/n)==h for n,h in H.items())
 w=openpyxl.load_workbook(root/'English Vocabulary Profile Online.xlsx',read_only=True,data_only=True)
 vs={i:r for i,r in enumerate(w['total(15696)'].values,1) if r[2]=='A1'};w.close()
 manual={}
 for tag,(os,rs) in GROUPS.items():
  for i in map(int,rs.split()):
   assert i not in manual and i in vs and not vs[i][4], (tag,i);manual[i]=(tag,os)
 vr=[]
 for i,r in vs.items():
  if i in manual: tag,os=manual[i];method='MODEL_GROUP_CANDIDATE'
  elif r[4] in TOP: tag,os=r[4],TOP[r[4]];method='TOPIC_CONTEXT_RETRIEVAL_ONLY'
  else:tag,os=None,[];method='UNRESOLVED'
  if i in {2013,2573,5076,9822,10330,11952,12697}: os=sorted(set(os)|{26})
  vr.append({'row':i,'outcomes':ids(os),'route':tag,'method':method})
 raw={x['id']:x for x in json.loads((root/'chunks.json').read_text())};safe=[x for x in json.loads((root/'chunks_generator_safe.json').read_text()) if x['level']=='A1'];idx=C.defaultdict(list)
 for i,r in vs.items():idx[(r[0],r[1],r[2])].append(i)
 cm={}
 for tag,(os,rs) in CH.items():
  for n in map(int,rs.split()):
   k=f'SAFE_CHUNK_{n:06d}';assert k not in cm;cm[k]=(tag,os)
 cr=[]
 for x in safe:
  orig=raw[x['canonical_chunk_id']];assert orig['level']=='A1';matches=idx[(orig['chunk'],orig.get('guideword'),'A1')];assert matches
  tag,os=cm.get(x['safe_id'],(None,[]));cr.append({'id':x['safe_id'],'canonical_chunk_id':x['canonical_chunk_id'],'evp_candidate_rows':matches,'outcomes':ids(os),'route':tag,'method':'MODEL_FUNCTION_CANDIDATE' if os else 'UNRESOLVED','scope_guard':'Lexical candidate only; alternative forms, meaning and HOLD not unlocked'})
 assert set(cm)=={x['safe_id'] for x in safe}
 with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(root/'ELS_R06_G04_Application02.zip') as z:
  assert len(z.namelist())==454 and z.testzip() is None;p=Path(td)/'db.sqlite';p.write_bytes(z.read('G04_research.sqlite'));assert sha(p)=='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
  c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True);c.execute('pragma query_only=on');assert c.execute('pragma integrity_check').fetchone()[0]=='ok' and not c.execute('pragma foreign_key_check').fetchall()
  A={int(i.split(':')[1]) for i, in c.execute("select id from source where kind='EGP' and level='A1'")};assert len(A)==99 and not A&HOLD
  em={}
  for tag,(os,rs) in EG.items():
   for i in map(int,rs.split()):
    assert i in A and i not in em,(tag,i);em[i]=(tag,os)
  assert set(em)==A,(A-set(em))
  er=[{'row':i,'route':tag,'outcomes':ids(os),'method':'MODEL_GRAMMAR_FOCUS_CANDIDATE'} for i,(tag,os) in sorted(em.items())]
  gr=[];edges=C.defaultdict(list)
  for a,b,d,t in c.execute("select r.id,r.from_node,r.to_node,r.relation_type from relation r"):
   edges[b].append((a,d,t,'FORWARD'));edges[d].append((a,b,t,'REVERSE'))
  egpn=C.defaultdict(set)
  for node,s in c.execute("select ns.node_id,ns.source_id from node_source ns join source s on s.id=ns.source_id where s.kind='EGP' and s.level='A1'"):egpn[node].add(int(s.split(':')[1]))
  for s,f,p,role,node,route in c.execute("select s.id,s.family_id,s.payload,s.role,ns.node_id,n.route from source s join node_source ns on s.id=ns.source_id join node n on n.id=ns.node_id where s.kind='GIU' order by s.id"):
   q=json.loads(p);part=q['r07_link_partition'];prior=sorted(set(part['ELIGIBLE_PRIOR_LINK_REVIEW_REQUIRED'])&A);rel=[{'relation_id':a,'egp_rows':sorted(egpn[d]),'relation_type':t,'direction':di} for a,d,t,di in edges[node] if d in egpn];blocked=route=='DEFER_TEACHING_WITH_REASON' or role=='DEFER_TEACHING_WITH_REASON';state='HOLD_RETAINED' if blocked else 'ANALYSIS_ONLY' if route=='ANALYSIS_ONLY' else 'A1_REVIEW_CANDIDATE' if prior or rel else 'NO_A1_ANCHOR_REVIEW_REQUIRED'
   anchors=set(prior)|{i for r in rel for i in r['egp_rows']};candidate_outcomes=sorted({o for i in anchors for o in em[i][1]}) if state=='A1_REVIEW_CANDIDATE' else []
   gr.append({'outcomes':ids(candidate_outcomes),'id':s,'family':f,'node':node,'source_role':role,'node_route':route,'prior_eligible_A1_rows':prior,'relation_A1_candidates':rel,'state':state,'cefr_assignment':'NOT_ASSIGNED'})
  assert len(gr)==753 and len({x['id'] for x in gr})==753 and len({x['family'] for x in gr})==29;c.close()
 assert len(vr)==784 and len(cr)==76 and len(manual)==306
 counts={'evp_routes':dict(C.Counter(x['method'] for x in vr)),'chunk_routes':dict(C.Counter(x['method'] for x in cr)),'giu_dispositions':dict(C.Counter(x['state'] for x in gr)),'giu_prior_A1_anchor':sum(bool(x['prior_eligible_A1_rows']) for x in gr),'giu_relation_A1_anchor':sum(bool(x['relation_A1_candidates']) for x in gr),'giu_candidate_outcome_links':sum(len(x['outcomes']) for x in gr),'giu_distinct_families':29,'egp_A1_research':99,'egp_A1_quarantine':10,'outcome_retrieval_counts':{k:sum(k in x['outcomes'] for x in vr) for k in ids(range(1,31))}}
 return {'task':'MR130R1','status':'FULL_SOURCE_DISPOSITION_CANDIDATE_NOT_SEMANTIC_ADMISSION','source_hashes':H,'counts':counts,'egp':er,'evp':vr,'safe_chunks':cr,'giu':gr,'limits':['Topic routes are retrieval candidates, not confirmed word-sense semantic mappings. Model group routes need independent review.','GIU relations and prior links are not equivalence, prerequisite or CEFR assignments.','No changes to G04 database; no teaching hold removal; no learner validation; no formal sequence.'],'canonical_admission':False,'G04_GLOBAL_PASS':'NOT_PROVEN','G05_HANDOFF':'LOCKED'}
if __name__=='__main__':
 d=run(Path(sys.argv[1]));Path(sys.argv[2]).write_text(json.dumps(d,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(d['counts'],ensure_ascii=False,indent=2))
