"""MR125: derived evidence-index labels and bounded App02 audit; no source promotion."""
import argparse, collections, json, sqlite3, tempfile, zipfile
from pathlib import Path
from G04_risk_scan import scan, sha, dg, require, ZIP_SHA, DB_SHA

OLD = {'ORIGIN_TYPE_UNCONFIRMED', 'TARGETED_TRANSCRIPT_RECONSTRUCTION_NOT_ORIGINAL_OCCURRENCE'}
EVP_SHA = '5195153bc1d3da3ef1a9d8c94f049a95bd3460174a828e015f8d6629943c1e15'

def run(archive, evp):
    baseline = scan(archive)
    require(sha(evp.read_bytes()) == EVP_SHA, 'unapproved EVP workbook')
    import openpyxl
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as td:
        p = Path(td)/'db.sqlite'; p.write_bytes(z.read('G04_research.sqlite'))
        rows = {}; counts = collections.Counter(); empty_book_fields = []
        with sqlite3.connect(p.as_uri()+'?mode=ro', uri=True) as c:
            c.row_factory = sqlite3.Row; c.execute('PRAGMA query_only=ON')
            for x in c.execute('select s.id,s.source_hash,s.payload,p.classification,p.payload as provenance from source s join provenance p on s.id=p.source_id order by s.id'):
                if x['classification'] not in OLD: continue
                src = json.loads(x['payload'])['source_record']; prov = json.loads(x['provenance'])
                evidence = src.get('evidence', []); book = src.get('book_evidence', []); ext = src.get('external_reference_ids', [])
                require(prov['source_hash']==x['source_hash'] and prov['origin_classification']==x['classification'], 'provenance identity')
                require(bool(evidence) and all(e.get('source_id') and isinstance(e.get('line_start'),int) and e['line_start']>0 and e['line_end']>=e['line_start'] and len(e.get('span_sha256',''))==64 for e in evidence), 'transcript index')
                require((len(evidence),len(book),bool(ext))==(prov['transcript_span_count'],prov['book_evidence_index_count'],prov['external_reference_ids_present']), 'index counts')
                reconstructed = x['classification'] != 'ORIGIN_TYPE_UNCONFIRMED'
                label = ('RECONSTRUCTED_TRANSCRIPT_INDEX' if reconstructed else 'TRANSCRIPT_INDEX_ORIGIN_FIELD_UNCONFIRMED') + ('_WITH_BOOK_INDEX' if book else '_NO_BOOK_INDEX_RECORDED')
                if 'book_evidence' in src and not book: empty_book_fields.append(x['id'])
                rows[x['id']]={'source_hash':x['source_hash'],'original_classification':x['classification'],'display_classification':label,'transcript_span_count':len(evidence),'book_index_count':len(book),'external_reference_ids':ext,'original_source_reverified':False,'historical_occurrence_verified':False,'canonical_admission':False}
                counts[label]+=1
            require(len(rows)==477 and set(rows)==set(baseline['limited_origin_sources']), 'overlay coverage')
        require(sha(p.read_bytes())==DB_SHA, 'DB mutated')
        contexts={x['id']:x for x in json.loads(z.read('G04_App02_contexts.json'))}; items=json.loads(z.read('G04_App02_items.json'))
        refs={r['workbook_row']:r for x in contexts.values() for r in x['lexical_refs']}
        w=openpyxl.load_workbook(evp,read_only=True,data_only=True)
        try:
            s=w['total(15696)']; values=s.values; header=next(values); matched=set()
            for i,v in enumerate(values,2):
                if i in refs:
                    r=refs[i]; entry=dict(zip(header,v)); require(entry==r['entry'] and dg(list(v))==r['row_digest'], 'EVP row mismatch'); matched.add(i)
            require(matched==set(refs),'EVP coverage')
        finally: w.close()
        audit={}; polarity=collections.Counter()
        for item in items:
            case,skill=item['id'].rsplit('-',1); context=contexts[case]; f=context['facts']; pro=f['pronoun']; subject=pro.capitalize(); plural=pro=='they'; be='are' if plural else 'is'; aux='do' if plural else 'does'
            phrase={'read':'read books','draw':'draw pictures'}; current={'read':'reading a book','draw':'drawing a picture'}
            require(item['skill']==skill and set(item['target_node_ids']) <= {n['id'] for n in context['selected_nodes']}, 'item target identity')
            if skill=='L':
                expected=current[f['current']].capitalize()+'.'; require(item['script']==context['script'] and item['answer']==expected and item['wrong']==current[f['not_current']].capitalize()+'.','L literal')
                risk='AUDIO_NOT_RENDERED; ACTIVITY_IDENTIFICATION_NOT_PRODUCTION'
            elif skill=='R':
                yes=f['habit']=='draw'; expected=('Yes, '+pro+' '+aux+'.') if yes else ('No, '+pro+' '+aux+' not.')
                require(item['passage']==context['script'] and item['answer']==expected,'R literal'); polarity['yes' if yes else 'no']+=1
                risk='BOUNDED_COMPREHENSION; NEGATION_TARGET_NOT_REQUIRED_ON_ALL_YES_ITEMS' if yes else 'BOUNDED_COMPREHENSION_NOT_INDEPENDENT_PRODUCTION'
            elif skill=='S':
                expected=f"{f['name']} {be} in the {f['location']}. {subject} {be} {f['state']}. {subject} {be} {current[f['current']]}.'"[:-1]
                require(item['fact_card']==f and item['answer']==expected and item['guided_starters'] and item['rubric'],'S literal/rubric')
                risk='NOT_RECORDED; GUIDED_REPEAT_NOT_UNFAMILIAR_TRANSFER'
            else:
                verb=f['habit']; affirmative=phrase[verb] if plural else {'read':'reads books','draw':'draws pictures'}[verb]
                expected=f"{subject} {affirmative} every day. {aux.capitalize()} {f['name']} {phrase[verb]} every day? Yes, {pro} {aux}. {subject} {aux} not {phrase[f['not_daily']]} every day. {subject} {be} not {current[f['not_current']]} now."
                require(item['fact_card']==f and item['answer']==expected and item['rubric'],'W literal/rubric')
                risk='MODEL_ANSWER_CONSISTENT; ALL_REFERENCE_POLAR_ANSWERS_YES; NO_LEARNER_RESPONSE'
            audit[item['id']]={'skill':skill,'reference_fact_consistency':'PASS','scope_limitation':risk,'target_ids':item['target_node_ids'],'formal_application_acceptance':False}
        require(len(audit)==32 and len(contexts)==8,'App02 scope')
        return {'decision':'EGP-GIU-MR-125','archive_sha256':ZIP_SHA,'original_db_sha256':DB_SHA,'overlay_counts':dict(counts),'overlay':rows,'empty_book_fields':empty_book_fields,'unchanged_other_GIU_records':276,'origin_claims_promoted':0,'source_or_node_changes':0,'pilot':{'items':audit,'contexts':len(contexts),'lexical_rows':sorted(matched),'lexical_rows_verified':len(matched),'reading_reference_polarity':dict(polarity),'distinct_habit_current_verbs':sorted({x['facts'][k] for x in contexts.values() for k in ['habit','current']}),'unfamiliar_transfer_proven':False,'full_lexical_chunk_coverage':False,'audio_verified':0,'learner_tests':0,'formal_application_acceptance':0},'retained_holds':baseline['retained_holds'],'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED'}

if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('archive',type=Path); a.add_argument('evp',type=Path); a.add_argument('output',type=Path); v=a.parse_args()
    require(v.output.resolve() not in {v.archive.resolve(),v.evp.resolve()},'cannot overwrite input')
    v.output.write_text(json.dumps(run(v.archive,v.evp),ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
