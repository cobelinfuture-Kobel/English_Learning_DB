"""MR-100 bounded facet review and typed-fact generator. Research only.
Usage: python G04_App02_build.py Application01.zip output.zip
Requires companion facet_reviews.tsv and relation_reviews.tsv.
"""
import collections, csv, hashlib, json, pathlib, sqlite3, tempfile, zipfile, sys
BASE_SHA='938554931a77a3c44d7248c40fc5b25af8b1a9c5c2c88e412c0dbe8b11e278b1'
DB_SHA='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817'
LOCK_SHA='af73f725833b101c729c603daf90b28bc6bb57c82f1a9c13ab26e8eeecab91e9'
HERE=pathlib.Path(__file__).parent
sha=lambda b:hashlib.sha256(b).hexdigest()
dg=lambda x:sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
encode=lambda x:json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True).encode()
def req(ok,msg):
    if not ok: raise ValueError(msg)
def read_tsv(name,n):
    rows=list(csv.reader((HERE/name).open(encoding='utf-8'),delimiter='\t'))
    req(all(len(x)==n and all(x) for x in rows),'TSV columns');return rows
# Explicit typed finite lexical inventory, not unrestricted inflection or CEFR model.
VERBS={'read':{'base':'read books','singular':'reads books','ing':'reading a book','lex':[6698,233]},'draw':{'base':'draw pictures','singular':'draws pictures','ing':'drawing a picture','lex':[2904,6578]}}
PLACES={'park':6791,'classroom':989}; STATES={'happy':4607,'tired':10425}
# Facts only; no prewritten sentences. Transfer swaps habitual and current actions,
# places and state, not just names. Pairs share person/number.
FACTS=[('B01','Ben','he','park','happy','read','draw'),('T01','Ben','he','classroom','tired','draw','read'),('B02','Mia','she','classroom','happy','draw','read'),('T02','Mia','she','park','tired','read','draw'),('B03','Tom and Lucy','they','park','tired','read','draw'),('T03','Tom and Lucy','they','classroom','happy','draw','read'),('B04','Sara and Jack','they','classroom','tired','draw','read'),('T04','Sara and Jack','they','park','happy','read','draw')]
# Exact author-reviewed node selection, not infer capabilities from keywords.
CORE=['F01F02-BE_AGREE','F01F02-BE_NP_SUBJECT','F01F02-PS_AGREE','F01F02-PS_HABIT','F01F02-PC_AFF_FORM','F01F02-PC_IN_PROGRESS','F01F02-PS_NEG','F01F02-PC_POLAR','F01F02-PS_YN','EGP-956','EGP-969','EGP-971']
SUPPORT=['F13F14-SUB_ROLE','F17F18-BE_ADJ','F25F26-IN_PLACE']
TARGETS={
'L':['F01F02-PC_AFF_FORM','F01F02-PC_IN_PROGRESS','EGP-956'],
'R':['F01F02-PS_HABIT','F01F02-PS_NEG','F01F02-PS_YN','EGP-969'],
'S':['F01F02-BE_AGREE','F01F02-BE_NP_SUBJECT','F01F02-PC_AFF_FORM','F01F02-PC_IN_PROGRESS','F13F14-SUB_ROLE','F17F18-BE_ADJ','F25F26-IN_PLACE'],
'W':['F01F02-PS_AGREE','F01F02-PS_HABIT','F01F02-PS_NEG','F01F02-PS_YN','F01F02-PC_POLAR','EGP-969','EGP-971']}

def generate(f):
    key,name,p,loc,state,habit,now=f
    req(p in ('he','she','they') and name and ((' and ' in name)==(p=='they')),'person-number contract')
    req(loc in PLACES and state in STATES and habit in VERBS and now in VERBS and habit!=now,'bounded fact vocabulary/contrast')
    be='are' if p=='they' else 'is'; do='do' if p=='they' else 'does'; P=p.capitalize(); h=VERBS[habit]; n=VERBS[now]; hv=h['base'] if p=='they' else h['singular']
    text=f'{name} {be} in the {loc}. {P} {be} {state}. {P} {hv} every day. {P} {do} not {n["base"]} every day. Right now, {p} {be} {n["ing"]}. {P} {be} not {h["ing"]}.'
    # "Does ... every day?" negative is about every-day frequency, not never.
    facts={'name':name,'pronoun':p,'location':loc,'state':state,'habit':habit,'current':now,'not_daily':now,'not_current':habit}
    q=f'{do.capitalize()} {name} {h["base"]} every day?'
    pos=f'Yes, {p} {do}.'
    neg=f'{P} {do} not {n["base"]} every day.'
    pcneg=f'{P} {be} not {h["ing"]} now.'
    vocab=sorted(set(h['lex']+n['lex']+[PLACES[loc],STATES[state]]))
    ask_positive=key in ('T01','B02','T03','B04')
    rverb=h if ask_positive else n; ranswer=pos if ask_positive else f'No, {p} {do} not.'; rwrong=f'No, {p} {do} not.' if ask_positive else pos
    return facts,text,vocab,{
      'L':{'script':text,'prompt':f'What {be} {name} doing right now?','answer':n['ing'].capitalize()+'.','wrong':h['ing'].capitalize()+'.','mode':'BOUNDED_REFERENCE','audio_status':'NOT_RENDERED_OR_VERIFIED'},
      'R':{'passage':text,'prompt':f'{do.capitalize()} {name} {rverb["base"]} every day?','answer':ranswer,'wrong':rwrong,'mode':'BOUNDED_REFERENCE'},
      'S':{'prompt':f'Say where {name} {be}, how {p} {be} feeling, and what {p} {be} doing now. Then repeat without a sentence starter.','fact_card':facts,'guided_starters':[name+' ...',P+' ...',P+' ...'],'reduced_support':'Remove the sentence starters; retain only the fact card.','answer':f'{name} {be} in the {loc}. {P} {be} {state}. {P} {be} {n["ing"]}.','mode':'OPEN_RESPONSE_RUBRIC','rubric':['preserve place, state and current activity','person-number agreement and complete progressive','accept grammatical semantically equivalent alternatives'],'automated_open_response_pass':False,'audio_status':'NOT_RECORDED'},
      'W':{'prompt':f'Write what {name} {do} every day, then ask and answer a yes/no question about that habit. Write what {p} {do} not do every day and what {p} {be} not doing now.','fact_card':facts,'answer':f'{P} {hv} every day. {q} {pos} {neg} {pcneg}','mode':'OPEN_RESPONSE_RUBRIC','rubric':['habit affirmative and negative distinguished','do/does + base verb in question and negative','finite BE plus not + ing in current-event denial','preserve every-day scope; not every day does not entail never','accept grammatical semantically equivalent alternatives'],'diagnosis_probe':{'incorrect':f'{P} {do} not {n["singular"]} every day.','correction':neg,'target':'auxiliary + base lexical verb'},'automated_open_response_pass':False}}

def build(base,output):
    req(sha(base.read_bytes())==BASE_SHA,'unapproved input')
    with zipfile.ZipFile(base) as z:
        old={n:z.read(n) for n in z.namelist()};req(len(old)==len(z.namelist())==439 and z.testzip() is None,'archive integrity')
    j=lambda n:json.loads(old[n]);m=j('G04_App01_manifest.json');req(set(m)==set(old)-{'G04_App01_manifest.json'} and all(sha(old[n])==h for n,h in m.items()),'manifest')
    lock=j('G04_entry_lock.json');req(dg(lock)==LOCK_SHA and sha(old['G04_research.sqlite'])==DB_SHA,'frozen entry')
    guard={};exec(old['els_scope_guard.py'],guard);g=guard['audit'](j('G03_ScopeFullFix_lock.json'),j('G03_F27_F28_ledger.json'),j('G03_GlobalClosure01_effective_nodes.json'),lock['scope_digest'],True);req(g['normalized']==1127 and not g['handoff_ready'],'original guard')
    prev={x['node_id']:x for x in j('G04_App01_skill_dispositions.json')};prevrel={x['id']:x for x in j('G04_App01_relation_inventory.json')};lex=j('G04_App01_lexical_bridge.json')['evp_rows']
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'db.sqlite';p.write_bytes(old['G04_research.sqlite'])
        with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c:
            c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON')
            req(c.execute('pragma integrity_check').fetchone()[0]=='ok' and not c.execute('pragma foreign_key_check').fetchall(),'db integrity')
            nodes={r['id']:dict(r) for r in c.execute('select * from node')};rels={r['id']:dict(r) for r in c.execute('select * from relation order by id')};src={r['id']:dict(r) for r in c.execute('select * from source')}
            req(set(nodes)==set(lock['nodes'])==set(prev) and all(dg(json.loads(n['payload']))==n['node_hash']==lock['nodes'][k] for k,n in nodes.items()),'node identities')
            req({k:x['source_hash'] for k,x in src.items()}==lock['sources'] and all(dg(json.loads(x['payload']))==x['source_hash'] for x in src.values()),'source identities')
            req(set(rels)==set(lock['relation_ids'])==set(prevrel) and all(not r['formal_merge'] and not r['hard_dependency'] and r['from_node'] in nodes and r['to_node'] in nodes for r in rels.values()),'relations')
            holds={r[0] for r in c.execute('select id from deployment_holds')};req(len(holds)==13,'hold scope')
            def trace(k):
                n=nodes[k];payload=json.loads(n['payload']);ss=[dict(x) for x in c.execute('select * from source_trace where node_id=? order by source_id',(k,))];req({x['source_id'] for x in ss}==set(payload['source_ids']) and all(x['source_hash']==lock['sources'][x['source_id']] for x in ss),'trace');return {'id':k,'form':n['form'],'meaning_use':n['meaning_use'],'boundary':n['boundary'],'node_digest':n['node_hash'],'sources':ss,'route':n['route'],'canonical_admission':False}
            # Group identical directed endpoint/type identities for consumer dedup only.
            # Every reason and source relation ID survives. No synonym/semantic merge.
            groups=collections.defaultdict(list)
            for k,r in rels.items():groups[(r['from_node'],r['to_node'],r['relation_type'])].append({'id':k,'reason':r['reason']})
            grp=[{'consumer_group_id':dg(list(k)), 'from_node':k[0],'to_node':k[1],'relation_type':k[2],'evidence':v,'semantic_equivalence':False,'hard_dependency':False,'status':'IDENTITY_GROUP_ONLY_NOT_SEMANTIC_VALIDATION'} for k,v in sorted(groups.items())]
            req(len(grp)==1033 and sum(len(x['evidence']) for x in grp)==1034,'relation grouping scope')
            def consume_relations(selected):
                req(set(selected)<=set(nodes),'unknown selected endpoint')
                return [v for v in grp if v['from_node'] in selected and v['to_node'] in selected]
            dtest=consume_relations({'G03-F15F16-SOME_ANY','G03-EGP-729'}); matched=[x for x in dtest if x['relation_type']=='PARTIAL_SCOPE'];req(len(matched)==1 and len(matched[0]['evidence'])==2,'consumer duplicate evidence preservation')
            # Consume all 24 original F01/F02 relations, preserve prior case links.
            prefix='G03_F01_F02_research_relations.json:'; rr=read_tsv('relation_reviews.tsv',4);expected={k for k in rels if k.startswith(prefix)};rd={prefix+x[0]:x[1:] for x in rr};req(set(rd)==expected and len(rr)==24,'relation review scope')
            related={rels[k][p] for k in rd for p in ('from_node','to_node')};scope={k for k in nodes if k.startswith('G03-F01F02-')}|related
            fr=read_tsv('facet_reviews.tsv',6);fd={'G03-'+x[0]:x[1:] for x in fr};req(len(fr)==len(fd)==46 and set(fd)==scope and not (scope&holds),'facet scope')
            facet=[]
            for k,v in fd.items():
                base_trace=trace(k); skills={s:{'proposal':v[i],'status':'MODEL_APPLICABILITY_PROPOSAL_NOT_LEARNER_VALIDATED'} for i,s in enumerate('LSRW')}
                if k.endswith('ING_SPELL'):
                    for s in 'LS':skills[s]['status']='NOT_DIRECTLY_ASSESSED_BY_SKILL_ALONE'
                if k.endswith('BE_CHUNK_CONTR'):
                    for s in 'LS':skills[s]['status']='AUDIO_EVIDENCE_PENDING'
                if k.endswith('EGP-719'):
                    for s in 'LS':skills[s]['status']='SCRIPT_OR_CONTEXT_PROPOSAL_AUDIO_UNVERIFIED'
                facet.append(base_trace|{'skills':skills,'review_note':v[4],'prior_status':prev[k]['status'],'status':'BOUNDED_MODEL_APPLICABILITY_REVIEW','learner_validation':False,'formal_sequence_validated':False})
            revrel=[{'relation_id':k,'original':prevrel[k],'from_trace':trace(rels[k]['from_node']),'to_trace':trace(rels[k]['to_node']),'disposition':v[0],'review_reason':v[1],'contrast_or_probe':v[2],'semantic_status':'SCOPED_MODEL_RELATION_REVIEW','equivalence_approved':False,'hard_dependency':False,'learner_validation':False} for k,v in rd.items()]
            req(all(v[0] in ('SHARED_SUPPORT','CONTRAST','NARROW_SCOPE','LEXICAL_RANGE_PENDING') for v in rd.values()),'review disposition')
            # Bounded typed-fact generator resolves real node/source and lexical identities before producing items.
            ids={'G03-'+k for k in CORE+SUPPORT};req(ids<=set(nodes) and not ids&holds,'generation scope');req(set('G03-'+k for v in TARGETS.values() for k in v)<=ids,'targets')
            traces={k:trace(k) for k in sorted(ids)}
            lexcheck={6698:('read','verb','WORDS'),233:('book','noun','FOR READING'),2904:('draw','verb','PICTURE'),6578:('picture','noun','DRAWING, ETC.'),6791:('park','noun',None),989:('classroom','noun',None),4607:('happy','adjective','PLEASED'),10425:('tired','adjective','WANTING REST')}
            for k,(lemma,pos,sense) in lexcheck.items():
                e=lex[str(k)]['entry'];req((e['Base Word'],e['Part of Speech'],e['Guideword'])==(lemma,pos,sense) and e['Level']=='A1','lexical sense mismatch')
            cases=[];items=[];tests=[]
            def literal(item,response):
                req(item['mode']=='BOUNDED_REFERENCE','open response cannot be literal graded');return ' '.join(response.casefold().rstrip('.!?').split())==' '.join(item['answer'].casefold().rstrip('.!?').split())
            for f in FACTS:
                facts,text,vocab,material=generate(f);key=f[0]
                ctx={'id':key,'facts':facts,'script':text,'selected_nodes':list(traces.values()),'selected_relation_groups':consume_relations(ids),'lexical_refs':[lex[str(k)] for k in vocab],'generator_scope':'FINITE_TYPED_FACT_RULES_NOT_GENERAL_NLG','canonical_admission':False,'full_lexical_validation':False,'sequence_validated':False,'variant':'CHANGED_FACTS' if key[0]=='T' else 'BASE_FACTS'};cases.append(ctx)
                for s,mat in material.items():
                    item=mat|{'id':key+'-'+s,'skill':s,'context_digest':dg(ctx),'target_node_ids':['G03-'+k for k in TARGETS[s]],'learner_status':'PROPOSED_NOT_RUN','research_only':True,'canonical_admission':False};items.append(item)
                    if s in 'LR':req(literal(item,item['answer']) and not literal(item,item['wrong']),'literal contrast');tests.append({'id':item['id'],'literal_reference_accepted':True,'contrast_rejected':True,'scope':'LITERAL_SMOKE_NOT_LEARNER_SCORE'})
            req(sum(x['answer'].startswith('Yes') for x in items if x['skill']=='R')==4 and sum(x['answer'].startswith('No') for x in items if x['skill']=='R')==4,'reading answer balance')
            # Separate baseline/transfer fact pairs and exact core identity. Avoid pretending learner transfer.
            for i in range(0,len(cases),2):
                a,b=cases[i:i+2];req(a['facts']['name']==b['facts']['name'] and a['facts']['pronoun']==b['facts']['pronoun'] and all(a['facts'][k]!=b['facts'][k] for k in ('location','state','habit','current')) and a['selected_nodes']==b['selected_nodes'],'changed scenario identity')
            negatives=[]
            def reject(label,fn):
                try:fn()
                except (ValueError,KeyError,sqlite3.OperationalError):negatives.append(label)
                else:raise AssertionError('accepted '+label)
            reject('unsupported verb',lambda:generate(('X','Ben','he','park','happy','fly','draw')))
            reject('subject-number mismatch',lambda:generate(('X','Ben and Mia','he','park','happy','read','draw')))
            reject('unsupported state',lambda:generate(('X','Ben','he','park','angry','read','draw')))
            reject('unsupported place',lambda:generate(('X','Ben','he','office','happy','read','draw')))
            reject('same current and habitual action',lambda:generate(('X','Ben','he','park','happy','read','read')))
            reject('open grading',lambda:literal(next(x for x in items if x['skill']=='W'),'yes'))
            reject('unknown node',lambda:trace('G03-UNKNOWN'))
            reject('held target',lambda:req('G03-EGP-347' not in holds,'hold'))
            reject('write frozen db',lambda:c.execute('delete from node'))
            req(sha(p.read_bytes())==DB_SHA,'db changed')
    # Additive facet/usage overlay. Existing prior rows remain exactly in historical file.
    reviewed={x['id']:x for x in facet}; genids={k for x in items for k in x['target_node_ids']}; overlay=[]
    for k,v in prev.items():
        row={'node_id':k,'node_digest':v['node_digest'],'previous_status':v['status'],'facet_review':reviewed.get(k),'app02_target_item_ids':[x['id'] for x in items if k in x['target_node_ids']],'status':'BOUNDED_MODEL_APPLICABILITY_REVIEW' if k in reviewed else v['status'],'canonical_admission':False}
        overlay.append(row)
    req(len(overlay)==1110 and all(x['status']=='HOLD_RETAINED' for x in overlay if x['node_id'] in holds),'overlay integrity')
    new_count=sum(v['status']=='SKILL_APPLICABILITY_PENDING' for k,v in prev.items() if k in reviewed)
    still=sum(x['status']=='SKILL_APPLICABILITY_PENDING' for x in overlay)
    req(still==999-new_count,'pending count')
    audit={'status':'G04_APPLICATION02_FACET_REVIEW_AND_TYPED_FACT_PILOT','base_sha256':BASE_SHA,'entry_lock_digest':LOCK_SHA,'original_db_sha256':DB_SHA,'original_guard':g,'facet_reviews':len(facet),'newly_reviewed_previous_pending':new_count,'remaining_applicability_pending':still,'skill_status_counts':dict(collections.Counter(x['status'] for x in overlay)),'relation_reviews':len(revrel),'relation_review_dispositions':dict(collections.Counter(x['disposition'] for x in revrel)),'remaining_individual_relation_reviews':1034-len(revrel),'historical_relation_records':1034,'consumer_endpoint_type_groups':len(grp),'duplicate_groups':[x for x in grp if len(x['evidence'])>1],'generated_contexts':len(cases),'generated_items':len(items),'generated_items_by_skill':dict(collections.Counter(x['skill'] for x in items)),'actual_target_nodes':len(genids),'selected_context_nodes':len(traces),'new_target_nodes_vs_app01_context':len(genids-{k for k,x in prev.items() if x['case_links']}),'literal_tests':len(tests),'reading_yes_no_balance':{'yes':4,'no':4},'consumer_group_regression':'PASS_1_GROUP_2_EVIDENCE','used_relation_groups':len({g['consumer_group_id'] for v in cases for g in v['selected_relation_groups']}),'negative_tests':negatives,'audio_verified':False,'learner_assessment_executed':0,'independent_validation':False,'canonical_admission':False,'formal_merge':False,'hard_dependency':False,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED','new_model_supplement':0,'cumulative_model_supplement':4,'next':'G04_FacetRelationshipAndApplicationCoverageGapResolution'}
    # Model authored readback must not be mistaken for independent or exhaustive automated QA.
    readable=['# Application02｜有限欄位生成研究樣本','研究限定；非正式教材；音訊未驗；學生未實測。','']
    for ctx in cases:
        readable+=['## '+ctx['id'],ctx['script'],'']
        for it in items:
            if it['id'].startswith(ctx['id']+'-'):readable += ['**'+it['skill']+'** '+it['prompt'],'參考答案：'+it['answer'],'']
            if it['id'].startswith(ctx['id']+'-') and it['skill']=='S':readable += ['初始支援：'+ ' / '.join(it['guided_starters']),it['reduced_support'],'']
            if it['id'].startswith(ctx['id']+'-') and it['skill']=='W':readable += ['錯誤對照：'+it['diagnosis_probe']['incorrect'],'修正：'+it['diagnosis_probe']['correction'],'']
    new={
      'G04_App02_facet_review.json':encode(facet),'G04_App02_relation_review.json':encode(revrel),'G04_App02_relation_consumer_groups.json':encode(grp),'G04_App02_skill_overlay.json':encode(overlay),'G04_App02_contexts.json':encode(cases),'G04_App02_items.json':encode(items),'G04_App02_literal_tests.json':encode(tests),'G04_App02_audit.json':encode(audit),'G04_App02_readable.md':'\n'.join(readable).encode(), 'G04_App02_readback.json':encode({'status':'MODEL_READBACK_SCOPED','case_count':8,'findings':['Habit and current action explicitly different; not every day does not entail never.','Singular names use is/does and lexical third singular; coordinated names use are/do and base form.','Reading question polarity balanced after initial all-No issue; speaking includes starter removal.','The finite generator uses authored rules, read/draw sense references, and explicit fact cards, not a general English generator.','Named people and pronoun values are supplied facts; no automatic gender inference or arbitrary NP parser.','Plural subjects may share an activity; no claim of distributive object count.','All eight scripts and four skill prompts have bounded scope; no verified audio or independent learner result.'],'readback_is_independent':False}), 'G04_App02_model_supplement_notice.json':encode({'new':0,'modified':0,'expanded':0,'cumulative':4,'reason':'existing knowledge application and bounded author proposals; no new substantive grammar knowledge','corpus_frequency':None,'learning_effectiveness':None})}
    for n in ('G04_App02_build.py','facet_reviews.tsv','relation_reviews.tsv'):new[n]=(HERE/n).read_bytes()
    req(not set(new)&set(old),'history collision');merged=old|new;manifest={k:sha(v) for k,v in merged.items()};merged['G04_App02_manifest.json']=encode(manifest)
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for k,v in sorted(merged.items()):z.writestr(k,v)
    with zipfile.ZipFile(output) as z:req(z.testzip() is None and len(z.namelist())==len(merged) and all(z.read(k)==v for k,v in old.items()) and all(sha(z.read(k))==h for k,h in manifest.items()),'output verify')
    # Exports alongside the research bundle.
    out=HERE/'out';out.mkdir(exist_ok=True)
    for k,v in new.items():
        if k.startswith('G04_App02_') and not k.endswith('.py'):(out/k).write_bytes(v)
    code={k:new[k].decode() for k in ('G04_App02_build.py','facet_reviews.tsv','relation_reviews.tsv')};(HERE/'G04_App02_code_transfer.json').write_text(json.dumps(code,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(audit|{'zip_size':output.stat().st_size,'zip_sha256':sha(output.read_bytes()),'files':len(merged),'history_preserved':len(old),'manifest_hashes':len(manifest),'code_blobs':{k:hashlib.sha1(b'blob '+str(len(new[k])).encode()+b'\0'+new[k]).hexdigest() for k in code}},ensure_ascii=False,indent=2))
if __name__=='__main__':build(pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]))
