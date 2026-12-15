"""Verify a small, hand-selected unit retrieval shortlist against exact project sources.
No semantic admission, task supply proof, or reuse license claim.
"""
import json,hashlib,pathlib,sys,openpyxl
root=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=root/'English Vocabulary Profile Online.xlsx';q=root/'chunks_generator_safe.json'
assert sha(p)=='5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15'
assert sha(q)=='601790d619f0951e9a29328f4ae177aa53ea8dba399e08771624d9adb026db02'
plans=[
('A1-01',[233,418,8388,8737],[147,645,3385]),('A1-02',[639,6630,6631,464],[2105,2137]),('A1-03',[6698,9193,7546,3817],[917,2552]),('A1-04',[6776,8448,8983,989],[75,2145,2450]),('A1-05',[7741,4607,1389,9335],[391,3482]),('A1-06',[5730,2504,10231,10344],[2002,1790,1507]),('A1-07',[5352,5033,3871,3679],[]),('A1-08',[8571,2729,6806,9042],[2571]),('A1-09',[10795,9956,10309,3704],[2302,2303]),('A1-10',[10197,6929,626,10176],[1448,2382,2925,2099,2197]),
('A2-01',[3,9904,639,464],[61,480,50]),('A2-02',[10674,9656,6380,5416],[986,1274]),('A2-03',[7927,9507,1255,6047],[2332,3189]),('A2-04',[9902,6757,5186,403],[74,1474,2141]),('A2-05',[10858,10951,11187,3817],[27,918]),('A2-06',[11119,328,4118,7260],[337,3337,2431]),('A2-07',[11199,11288,11290,8048],[2528,346]),('A2-08',[1610,3263,1515,2992],[580,165]),('A2-09',[578,2001,10877,11171],[2374,2566]),('A2-10',[6371,10195,1650,9918],[2363,1113]),('A2-11',[2214,11172,10927,3896],[2254,1539]),('A2-12',[1388,7992,4593,6793],[2369]),('A2-13',[4852,6361,6984,3811],[1708,1939,1717]),('A2-14',[11069,7857,5827,7260],[1795,2037]),('A2-15',[1631,10795,10026,4234],[2407,2302]),('A2-16',[8755,6984,692,11042],[16,149,1477]),('A2-17',[3416,6359,1644,10796],[646,924]),('A2-18',[7224,10197,10108,10024],[1774,2752,2382]),('A2-19',[5125,5318,4784,10179],[2928,1455,2114,2441]),('A2-20',[7212,11303,11298,8931],[]),('A2-21',[41,104,12,7293],[1462,1461]),('A2-22',[5089,5095,8352,3509],[120,2084,2941,663]),('A2-23',[5292,9911,736,10346],[2016]),('A2-24',[3867,9193,10026,10197],[511,1926,1753])]
rows=list(openpyxl.load_workbook(p,read_only=True,data_only=True)['total(15696)'].values)
chunks={x['safe_id']:x for x in json.load(open(q))};result=[]
for u,ids,nums in plans:
 allowed=['A1'] if u.startswith('A1') else ['A1','A2'];hits=[];ch=[]
 for i in ids:
  r=rows[i-1];assert r[2] in allowed,(u,i);hits.append({'row':i,'word':r[0],'guideword':r[1],'level':r[2],'pos':r[3]})
 for n in nums:
  sid=f'SAFE_CHUNK_{int(n):06d}';r=chunks[sid];assert r['level'] in allowed and r['generator_allowed'],(u,sid);ch.append({k:r[k] for k in ['safe_id','chunk','guideword','level','usage_class']})
 result.append({'unit':u,'evp_candidates':hits,'safe_candidates':ch,'status':'RETRIEVAL_ONLY_NOT_TASK_SUPPLY'})
report={'source_sha256':{p.name:sha(p),q.name:sha(q)},'units':result,'status':'RETRIEVAL_ONLY_NOT_TASK_SUPPLY','python':sys.version.split()[0],'openpyxl':openpyxl.__version__}
out.write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf8')
print(json.dumps({'units':len(result),'evp_links':sum(len(u['evp_candidates']) for u in result),'unique_evp':len({r['row'] for u in result for r in u['evp_candidates']}),'chunk_links':sum(len(u['safe_candidates']) for u in result),'unique_chunks':len({r['safe_id'] for u in result for r in u['safe_candidates']}),'zero_chunks':[u['unit'] for u in result if not u['safe_candidates']]},ensure_ascii=False))
