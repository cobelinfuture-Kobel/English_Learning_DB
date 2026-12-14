from pathlib import Path
import json, hashlib, zipfile, collections
root=Path('/mnt/data/els_work'); app=root/'g04/app01'; out=app/'out'; base=root/'ELS_R06_G04_Entry01.zip'
load=lambda n:json.loads((out/n).read_text()); digest=lambda b:hashlib.sha256(b).hexdigest(); dg=lambda x:digest(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
a=load('G04_App01_audit.json');ctx=load('G04_App01_contexts.json');items=load('G04_App01_items.json');sr=load('G04_App01_skill_dispositions.json');rels=load('G04_App01_relation_inventory.json');lex=load('G04_App01_lexical_bridge.json');tests=load('G04_App01_smoke_tests.json');contrasts=load('G04_App01_contrasts.json')
assert len(items)==len({x['id'] for x in items})==88
assert len(ctx)==11 and len(sr)==len({x['node_id'] for x in sr})==1110 and len(rels)==1034
assert len(tests)==44 and all(x['reference_accepted'] and x['contrast_rejected'] for x in tests)
assert len(contrasts)==22 and len(a['guard_negative_names'])==12
held={x['node_id'] for x in sr if x['status']=='HOLD_RETAINED'}
for k,x in ctx.items():
 assert not ({n['id'] for n in x['nodes']} & held)
 for v in (1,2):
  rows=[r for r in items if r['case_id']==k and r['variant']==v]
  assert len(rows)==4 and {r['skill'] for r in rows}==set('LSRW')
  assert all(r['context_digest']==dg(x) and r['research_only'] and not r['canonical_admission'] and r['learner_status']=='PROPOSED_NOT_RUN' for r in rows)
  for r in rows:
   assert set(r['selected_node_ids'])=={n['id'] for n in x['nodes']}
   if r['skill'] in 'SW':assert r['automated_open_response_pass'] is False
   if r['skill']=='L':assert r['audio_status']=='NOT_RENDERED_OR_VERIFIED'
notes={
'P01':'Location retrieval and plural reference are distinct comprehension tasks. Coordinated subject and they/are in S/W references. No claim every BE facet is tested.',
'P02':'Habit/current event distinction present; frequency and progressive structure visible. L asks current object and R distinguishes current/habit. No claim all tense uses.',
'P03':'Past background/event join and temporal understanding. L asks background activity; R asks who entered. This is not evidence of every past aspect or just usage.',
'P04':'Completion/noncompletion/ongoing distinguished; still writing is stated, not inferred from not yet alone. L/R use different facts.',
'P05':'Past passive and future visit reference kept separate; L asks plan timing; R asks building. Opening years are fictional case facts, not factual public claims.',
'P06':'Count question vs request for water; countable plural contrasted with mass noun. R now asks request content rather than grammar terminology.',
'P07':'Referents, explicit capacity threshold and comparison direction. L asks sufficient bag, R asks insufficient bag; no absolute size inference.',
'P08':'Book transfer and conditional return. Passage does not specify return when condition fails; R answer avoids denying the antecedent. Relative clause occurs but S/W production does not cover every selected facet.',
'P09':'Travel duration vs passed place; explicit-you instruction and imperative both visible. No real-world route, timing or location claim.',
'P10':'Reason/time clause plus clothing particle placement. Corrected sense IDs CLOTHES and REMOVE instead of FLY; R asks reason, not grammar terminology.',
'P11':'Consumption and shopping pattern in input; looking for vs looking at visible. S/W emphasize shopping and search; wait for is context exposure, not individual mastery.'}
review={'status':'MODEL_READBACK_SCOPED','case_reviews':[{'case_id':k,'variant_count':2,'items_read':8,'note':notes[k],'semantic_or_pedagogical_acceptance':'BOUNDED_EXEMPLAR_ONLY_NOT_INDEPENDENT'} for k in sorted(ctx)],'readback_items':88,'known_fixes':[{'issue':'incorrect_count_due_to_defaultdict_insertion','repair':'count nonempty usage lists','actual_context_node_count':72},{'issue':'take off selected by surface form, wrong FLY sense','repair':'select clothing REMOVE and put on CLOTHES existing safe identities; case-specific binding + negative tests','rejected':'SAFE_CHUNK_003030','retained':['SAFE_CHUNK_003111','SAFE_CHUNK_002662']},{'issue':'reading probes had grammar-metalanguage questions','repair':'replace with passage-specific comprehension and conditional inference prompts; rerun literal answer tests'}], 'limitations':['Preauthored model scenario plans assembled after database retrieval; not a general-purpose autonomous generator.','Closed-answer tests are exact normalized answer smoke tests; not full answer-variant grading.','No verified audio, live speech, formal sequencing, full lexical coverage, or independent learner outcomes.','All 1110 skill dispositions carry pending/not individually validated status; 999 untouched applicability, 69 case context, 29 analysis-only, 13 hold.','21 relation identities co-occur in cases; 1034 endpoint inventory and 51 reuse supports retained; not semantic acceptance of all relations.','NGSL exact lemma probes matched 30/32; shopping and tired unmatched, not proven absent by morphological identity.','No new linguistic knowledge supplement, canonical admission, hard dependency or G05 handoff.']}
(out/'G04_App01_readback_review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2,sort_keys=True))
# Human-readable sample bank. Separate the source script, task, and answer; explicitly label research only.
lines=['# G04 Application01 四技能研究教材樣本','', '研究限定：非正式教材、未驗音訊、未驗學生學習成效。每個情境兩個版本，共88項。參考答案與診斷例供研究使用，開放作答不採字串自動判分。','']
for k,x in sorted(ctx.items()):
 lines+=['## '+k+' — '+x['title'],'', '目標：'+x['target'],'','知識身份：'+', '.join(n['id'] for n in x['nodes']),'', 'EVP列號：'+', '.join(map(str,x['selected_evp_rows']))+'；Chunks：'+(', '.join(x['selected_chunk_ids']) or '本例未指定語塊身份'),'']
 for v in (1,2):
  l,s,r,w=[next(z for z in items if z['case_id']==k and z['variant']==v and z['skill']==skill) for skill in 'LSRW']
  lines += [f'### 情境 {v}','', '**Listening（教師文本／未驗音訊）**','',l['script'],'',l['prompt'],'','參考答案：'+l['reference_answer'],'','**Speaking**','',s['prompt'],'','提示：'+s['guided_fact_card'],'','撤除例句提示：'+s['reduced_support'],'','參考作答：'+s['reference_answer'],'','**Reading**','',r['passage'],'',r['prompt'],'','參考答案：'+r['reference_answer'],'','**Writing**','',w['prompt'],'','提示：'+w['fact_card'],'','參考作答：'+w['reference_answer'],'','錯誤診斷：'+w['diagnosis_probe'],'','修正：'+w['diagnosis_reference'],'']
(out/'G04_App01_readable.md').write_text('\n'.join(lines),encoding='utf-8')
(out/'G04_App01_README.md').write_text('''# G04 Application01\n\nMR-100 scoped application pilot. The frozen Entry01 SQLite is unchanged.\n\nRun with Python and openpyxl: `python G04_application_build.py ELS_R06_G04_Entry01.zip <original-assets-dir> <output-dir>`; the six original lexical assets must match the code-pinned SHA256. Source workbook files are not recopied.\n\nRead `G04_App01_readable.md` for the 88 exemplar items; the JSON contexts, items, lexical bridge, contrasts, skill dispositions and relation inventory retain traceability. `G04_App01_audit.json` is program output; `G04_App01_readback_review.json` is model content readback, not independent validation. 72 unique context nodes (69 non-analysis and 3 analysis support); 999 node skill dispositions pending; 29 analysis-only (including the 3 used), 13 holds. 29 family coverage is representation only. 44 literal reference/contrast tests and 12 guard rejections are not student scores. 21 co-occurring relation IDs are not independently validated. No autonomous generation claim, no G05 unlock.\n\nNext: G04_FacetRelationshipAndApplicationCoverageGapResolution; classify applicability, preserve analysis/HOLD, examine remaining relation and lexical gaps by grouped facets, do not force 1110×4 items.\n''',encoding='utf-8')
files={p.name:p.read_bytes() for p in sorted(out.iterdir()) if p.is_file()};files.update({n:(app/n).read_bytes() for n in ['G04_application_build.py','G04_application_specs.py','pack_review.py']})
with zipfile.ZipFile(base) as z:
 old={n:z.read(n) for n in z.namelist()};assert not set(files)&set(old);allfiles=old|files
manifest={n:digest(b) for n,b in sorted(allfiles.items())};allfiles['G04_App01_manifest.json']=json.dumps(manifest,sort_keys=True,ensure_ascii=False,indent=2).encode()
final=root/'ELS_R06_G04_Application01.zip'
with zipfile.ZipFile(final,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,b in allfiles.items():z.writestr(n,b)
with zipfile.ZipFile(final) as z:
 assert z.testzip() is None and len(z.namelist())==len(allfiles) and all(z.read(n)==b for n,b in old.items()) and all(digest(z.read(n))==h for n,h in manifest.items())
transfer={n:(app/n).read_text() for n in ['G04_application_build.py','G04_application_specs.py','pack_review.py']};(app/'G04_App01_code_transfer.json').write_text(json.dumps(transfer,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'zip':str(final),'size':final.stat().st_size,'sha256':digest(final.read_bytes()),'files':len(allfiles),'prior_preserved':len(old),'new_files':len(files)+1,'manifest_hashes':len(manifest),'code_blobs':{n:hashlib.sha1(('blob '+str(len(s.encode()))+'\0').encode()+s.encode()).hexdigest() for n,s in transfer.items()}},indent=2))
