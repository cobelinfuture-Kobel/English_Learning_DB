"""MR126 bounded successor overlay; not a learner test or curriculum."""
import collections, copy, hashlib, json, sys, zipfile
from pathlib import Path
SHA='012e7da51c2a4729afd81b346df969c4e27824aa42e4da573e2c889ba2ebe64a'
def require(ok, label):
    if not ok: raise ValueError(label)
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def run(path):
    require(digest(path.read_bytes())==SHA,'frozen archive')
    with zipfile.ZipFile(path) as z:
        cs=json.loads(z.read('G04_App02_contexts.json')); items=json.loads(z.read('G04_App02_items.json'))
    require(len(cs)==8 and len(items)==32,'scope')
    C={c['id']:c for c in cs}; I={i['id']:i for i in items}
    require(len(C)==8 and set(I)=={c+'-'+s for c in C for s in 'LRSW'},'identity')
    swap={'B01','T01','B04','T04'}
    phrase={'read':'read books','draw':'draw pictures'}; ing={'read':'reading a book','draw':'drawing a picture'}
    agree={'read':'reads books','draw':'draws pictures'}
    out={}; facts={}; checks=collections.Counter(); cells=collections.Counter(); wp=collections.Counter()
    for cid,c in C.items():
        f=copy.deepcopy(c['facts']); require(f['habit']!=f['current'],'original confound'); require(f['not_daily']!=f['habit'] and f['not_current']!=f['current'],'original polarity')
        if cid in swap: f['current'],f['not_current']=f['not_current'],f['current']
        facts[cid]={'original_context_sha256':digest(encode(c)),'facts':f,'context_changed':cid in swap,'lexical_refs_unchanged':True}
        cells[f['habit']+'/'+f['current']]+=1
        pro=f['pronoun']; sub=pro.capitalize(); pl=pro=='they'; be='are' if pl else 'is'; aux='do' if pl else 'does'; aff=phrase[f['habit']] if pl else agree[f['habit']]
        first=f"{f['name']} {be} in the {f['location']}. {sub} {be} {f['state']}."; hab=f"{sub} {aff} every day. {sub} {aux} not {phrase[f['not_daily']]} every day."; now=f"Right now, {pro} {be} {ing[f['current']]}. {sub} {be} not {ing[f['not_current']]} .".replace(' .','.')
        script=first+' '+hab+' '+now
        facts[cid]['script']=script; facts[cid]['successor_context_sha256']=digest(encode({'facts':f,'script':script}))
        for s in 'LRSW':
            key=cid+'-'+s; old=I[key]; require(old['skill']==s and not old['canonical_admission'] and old['learner_status']=='PROPOSED_NOT_RUN','guard')
            require(set(old['target_node_ids'])<={n['id'] for n in c['selected_nodes']},'target reference')
            rec={'id':key,'original_item_sha256':digest(encode(old)),'successor_context_sha256':facts[cid]['successor_context_sha256'],'original_target_ids':old['target_node_ids'],'skill':s,'prompt':old['prompt'],'canonical_admission':False,'learner_status':'PROPOSED_NOT_RUN','formal_application_acceptance':False}
            if s=='L':
                rec.update(script=script,answer=ing[f['current']].capitalize()+'.',wrong=ing[f['not_current']].capitalize()+'.',evidence_scope='CURRENT_ACTIVITY_RECOGNITION_ONLY',target_candidates=['G03-F01F02-PC_IN_PROGRESS','G03-EGP-956'],context_or_unisolated=['G03-F01F02-PC_AFF_FORM'],audio_status='NOT_RENDERED_OR_VERIFIED',administration='Audio only before transcript or same-context reading; record response before feedback.')
                require(rec['answer']!=rec['wrong'] and ing[f['current']] in now,'L answer'); checks['L']+=1
            elif s=='R':
                yes=f['habit']=='draw'; rec.update(passage=script,answer=f"Yes, {pro} {aux}." if yes else f"No, {pro} {aux} not.",wrong=f"No, {pro} {aux} not." if yes else f"Yes, {pro} {aux}.",evidence_scope='HABIT_PROPOSITION_RECOGNITION_ONLY',target_candidates=['G03-F01F02-PS_HABIT','G03-F01F02-PS_YN'],context_or_unisolated=['G03-F01F02-PS_NEG','G03-EGP-969'],administration='Record choice before feedback; no same-context audio answer exposure. Negative clause comprehension not isolated because affirmative alternative is supplied.')
                require(rec['answer']!=rec['wrong'],'R answer'); checks['R']+=1
            elif s=='S':
                rec.update(fact_card=f,answer=f"{first} {sub} {be} {ing[f['current']] }.",prompt=old['prompt'].split(' Then repeat')[0],guided_starters=old['guided_starters'] if cid.startswith('B') else [],evidence_scope='GUIDED_PRODUCTION' if cid.startswith('B') else 'CHANGED_FACTS_UNPROMPTED_CANDIDATE',target_candidates=old['target_node_ids'],context_or_unisolated=[],audio_status='NOT_RECORDED',rubric=['place meaning','state meaning','current action meaning','subject/reference and BE agreement','progressive form','independent attempt / starter exposure recorded'],administration='T first attempt without starters or model answer; any earlier same-name/fact exposure must be logged. Accept equivalent wording for meaning; score targeted form separately. Not novel lexical transfer or interaction.')
                checks['S']+=1
            else:
                positive=cid in {'B01','B04','T02','T03'}; wp['yes' if positive else 'no']+=1; asked=f['habit'] if positive else f['not_daily']; polarity=f"Yes, {pro} {aux}." if positive else f"No, {pro} {aux} not."
                rec.update(fact_card=f,prompt=f"Write what {f['name']} {'do' if pl else 'does'} every day. Write and answer a yes/no question asking whether {pro} {phrase[asked] if pl else agree[asked]} every day. Write what {pro} {'do' if pl else 'does'} not do every day and what {pro} {be} not doing now.",answer=f"{sub} {aff} every day. {aux.capitalize()} {f['name']} {phrase[asked]} every day? {polarity} {sub} {aux} not {phrase[f['not_daily']]} every day. {sub} {be} not {ing[f['not_current']]} now.",evidence_scope='BOUNDED_WRITTEN_PRODUCTION',target_candidates=old['target_node_ids'],context_or_unisolated=[],rubric=['affirmative habitual meaning and agreement','question auxiliary and base verb','answer polarity and reference','negative habit and every-day scope','negative current action and BE + ing','meaning-equivalent alternatives scored separately from required form'],administration='No model answer before first response. Never accept never as equivalent to not every day without extra evidence. Record prompt support.')
                require((asked==f['habit'])==positive and (asked==f['not_daily'])!=positive,'W polarity'); checks['W']+=1
            out[key]=rec
    require(set(cells.values())=={2} and len(cells)==4,'2x2 balance'); require(wp=={'yes':4,'no':4},'W balance'); require(set(out)==set(I),'same IDs')
    # A shortcut using the other time reference only now succeeds 4/8 regardless of same/opposite rule.
    require(sum(f['facts']['habit']==f['facts']['current'] for f in facts.values())==4,'confound')
    return {'decision':'EGP-GIU-MR-126','archive_sha256':SHA,'contexts':facts,'items':out,'counts':{'original_contexts':8,'successor_contexts':8,'original_items':32,'successor_items':32,'changed_contexts':4,'reference_checks':dict(checks),'habit_current_cells':dict(cells),'writing_polarity':dict(wp),'lexical_actions':2,'new_items':0,'audio_verified':0,'learner_tests':0,'formal_application_acceptance':0},'limitations':['Counterbalance eliminates this specific perfect shortcut, not every guessing strategy.','Reference checks are typed-fact checks, not scoring learner answers.','Same two verbs and four names/pairs; changed-facts probes are not unfamiliar lexical transfer.','L and R share source scripts: avoid cross-mode exposure or log contamination.','S and W analytic rubric dimensions require human/validated scoring; do not score by exact string.','No full chunk coverage or GIU source promotion.'],'research_only':True,'G04_global_pass':'NOT_PROVEN','G05_handoff':'LOCKED'}
if __name__=='__main__':
    a,o=map(Path,sys.argv[1:]); require(a.resolve()!=o.resolve(),'no input overwrite'); o.write_text(json.dumps(run(a),ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
