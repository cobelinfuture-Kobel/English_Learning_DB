"""MR129 independent curriculum resource inventory; no curriculum or teaching admission."""
import collections as C, hashlib, json, sqlite3, tempfile, zipfile, sys
from pathlib import Path
import openpyxl

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def tally(rows): return dict(sorted(C.Counter(rows).items()))
def req(ok,msg):
    if not ok: raise ValueError(msg)
def run(root):
    names=['ELS_R06_G04_Application02.zip','English Grammar Profile Online.xlsx','English Vocabulary Profile Online.xlsx','chunks.json','chunks_generator_safe.json']
    hashes={n:sha(root/n) for n in names}
    req(hashes[names[0]]=='012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a','archive identity')
    with zipfile.ZipFile(root/names[0]) as z, tempfile.TemporaryDirectory() as td:
        p=Path(td)/'frozen.sqlite';p.write_bytes(z.read('G04_research.sqlite')); req(sha(p)=='c5e98d49928768d8b5c009428147f0bceaa92f142e22e570e350a8728b236817','DB identity')
        e=json.loads(z.read('eligibility_reconciliation.json')); elig={x['row']:x for x in e['egp']}
        with sqlite3.connect(p.as_uri()+'?mode=ro',uri=True) as c:
            c.execute('pragma query_only=on'); frozen={int(i.split(':')[1]):l for i,l in c.execute("select id,level from source where kind='EGP'")}; giu=c.execute("select count(*),count(distinct family_id) from source where kind='GIU'").fetchone(); count={t:c.execute('select count(*) from '+t).fetchone()[0] for t in ('node','relation','source')}; held=c.execute("select count(*) from node where route='DEFER_TEACHING_WITH_REASON'").fetchone()[0];
        a=openpyxl.load_workbook(root/names[1],read_only=True,data_only=True)
        egp=[]
        for i,r in enumerate(a['Data'].values,1):
            l=str(r[3]).strip()
            if l not in ('A1','A2'): continue
            q=elig[i];req(q['source_id']==r[0] and q['level']==l,'EGP identity');status='G04_RESEARCH' if i in frozen else 'QUARANTINE_GAP_ONLY';req((frozen.get(i)==l and q['eligibility']=='ELIGIBLE_FOR_SEMANTIC_REVIEW') if i in frozen else q['eligibility']==status,'EGP disposition')
            egp.append({'row':i,'level':l,'category':r[1],'subcategory':r[2],'status':status,'prior_membership':q['r07_membership'],'prior_hold_finding_ids':q['r07_record']['hold_finding_ids'],'prior_descriptor_disposition':q['r07_record']['descriptor_disposition']})
        a.close();req(len(egp)==400 and set(frozen)=={r['row'] for r in egp if r['status']=='G04_RESEARCH'},'EGP coverage')
        b=openpyxl.load_workbook(root/names[2],read_only=True,data_only=True);v=[];ix=C.defaultdict(list)
        for i,r in enumerate(b['total(15696)'].values,1):
            if r[2] in ('A1','A2'):
                v.append((i,r));ix[(r[0],r[1],r[2])].append(i)
        b.close();raw=json.loads((root/names[3]).read_text());safe=json.loads((root/names[4]).read_text());byid={x['id']:x for x in raw};chunk=[]
        for x in raw:
            if x['level'] in ('A1','A2'):
                rows=ix[(x['chunk'],x.get('guideword'),x['level'])];req(bool(rows),'chunk lexical key');chunk.append({'id':x['id'],'level':x['level'],'evp_candidate_rows':rows})
        safe_a=[x for x in safe if x['level'] in ('A1','A2')];req(all(x['canonical_chunk_id'] in byid and x['level']==byid[x['canonical_chunk_id']]['level'] for x in safe_a),'safe canonical identity/level')
        pil={};refs=set()
        for f in ['G04_App01_items.json','G04_App02_items.json']:
            items=json.loads(z.read(f));ids={n for x in items for n in x.get('target_node_ids',x.get('selected_node_ids',[]))};refs|=ids;pil[f]={'items':len(items),'skills':tally(x['skill'] for x in items),'reference_nodes':len(ids),'direct_target_only':f.startswith('G04_App02')}
        return {'decision':'EGP-GIU-MR-129','source_hashes':hashes,'frozen_counts':count,'frozen_teaching_holds':held,'egp':{'rows':egp,'counts':{l:{'original':sum(x['level']==l for x in egp),'frozen':sum(x['level']==l and x['status']=='G04_RESEARCH' for x in egp),'quarantine':sum(x['level']==l and x['status']!='G04_RESEARCH' for x in egp)} for l in ('A1','A2')},'categories':{cat:{l:[sum(x['category']==cat and x['level']==l for x in egp),sum(x['category']==cat and x['level']==l and x['status']=='G04_RESEARCH' for x in egp)] for l in ('A1','A2')} for cat in sorted({x['category'] for x in egp})}},'giu':{'records':giu[0],'families':giu[1],'level_assignment':'NOT_ASSIGNED'},'evp':{'record_counts':tally(r[2] for i,r in v),'unique_base_words':{l:len({r[0] for i,r in v if r[2]==l}) for l in ('A1','A2')},'unique_base_words_cumulative':len({r[0] for i,r in v}),'row_ids_by_level':{l:[i for i,r in v if r[2]==l] for l in ('A1','A2')}},'chunks':{'raw_counts':tally(x['level'] for x in chunk),'safe_counts':tally(x['level'] for x in safe_a),'raw_source_keys_matched':len(chunk),'safe_canonical_ids_and_level_matched':len(safe_a),'candidate_row_links':chunk,'safe_ids':[x['safe_id'] for x in safe_a],'claim':'exact base/guideword/level key linkage, not semantic/rights/pedagogical acceptance'},'pilot':{'frozen':pil,'union_context_or_target_nodes':len(refs),'learner_tests':0},'canonical_admission':False,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED','limits':['No formal sequence or new course. Counts are resource inventory, not competence coverage. Prior safe-layer labels and GIU source order not inherited as pedagogy. No original GIU content re-verification.']}
if __name__=='__main__':
    root,out=map(Path,sys.argv[1:]);out.write_text(json.dumps(run(root),ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
