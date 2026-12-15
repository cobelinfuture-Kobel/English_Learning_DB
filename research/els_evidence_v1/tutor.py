"""Adult-supervised research teaching loop. No LLM, speech recognition or formal admission."""
import copy, hashlib, json
from datetime import datetime, timedelta, timezone
from pathlib import Path

GATE='HOLD_R07_MEMBERSHIP_NOT_VERIFIED'
STAGES=('guided_full','guided_reduced','independent','transfer','review1','review7')

def require(ok, msg):
    if not ok: raise ValueError(msg)

def fingerprint(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def time(now):
    require(isinstance(now,datetime) and now.utcoffset() is not None,'timezone-aware clock required')
    return now

def parse(s): return datetime.fromisoformat(s)

def validate(curr):
    require(curr['mode']=='RESEARCH_ONLY' and curr['gate']==GATE,'research gate')
    seen=set(); ids=set()
    for c in curr['cards']:
        require(c['id'] not in seen and c['gate']==GATE and c['canonical_admission'] is False,'card gate/ID')
        require(c['requires_card'] is None if not seen else c['requires_card']==last,'pilot order')
        require(set(c['recycle'])<=seen,'forward recycle')
        require(bool(c['words']) and bool(c['form']) and bool(c['demo']) and bool(c['repair']),'missing teaching')
        require([t['stage'] for t in c['tasks']]==list(STAGES),'task stages')
        for t in c['tasks']:
            require(t['id'] not in ids and set(t['required_words'])<=set(c['words']) and t['required_forms']==[c['form']],'task scope')
            require(bool(t['criteria']) and set(t['criteria'])<= {'meaning','referent','target_form','complete_sentence'},'rubric')
            require(t['channel'] in ('oral','selected_channel') and (c['mode']!='oral' or t['channel']=='oral'),'channel')
            ids.add(t['id'])
        require(len({t['prompt'] for t in c['tasks']})==len(STAGES),'repeat prompt')
        seen.add(c['id']);last=c['id']
    require(len(seen)>0,'empty curriculum')
    return True

def start(curr,channel,now):
    validate(curr);time(now); require(channel in ('oral','written'),'unknown channel')
    return {'version':curr['version'],'fingerprint':fingerprint(curr),'channel':channel,'last_at':now.isoformat(),'records':{c['id']:{'phase':'TEACH','word_checks':{},'taught':False,'events':[],'passed':[], 'transfer_at':None,'review1_at':None,'retry_due':None,'fresh_task':None,'repair':None} for c in curr['cards']},'pending':None,'parallel_observations':[]}

def guard(curr,state,now):
    validate(curr); time(now);require(state['fingerprint']==fingerprint(curr) and state['version']==curr['version'],'curriculum changed')
    require(now>=parse(state['last_at']),'clock moved backwards')

def get_card(curr,cid): return next(c for c in curr['cards'] if c['id']==cid)

def due(r,stage):
    if stage=='review1': d=parse(r['transfer_at'])+timedelta(hours=24)
    else: d=max(parse(r['transfer_at'])+timedelta(days=7),parse(r['review1_at'])+timedelta(hours=144))
    if r['retry_due']:d=max(d,parse(r['retry_due']))
    return d

def channel(c,s): return 'oral' if c['mode']=='oral' else s['channel']

def pick(curr,s,now):
    # Repair and due reviews before new content. No delayed review before its due time.
    for c in curr['cards']:
        r=s['records'][c['id']]
        if r['phase']=='REPAIR':return c,r
    for c in curr['cards']:
        r=s['records'][c['id']]
        if r['phase'] in ('review1','review7') and now>=due(r,r['phase']):return c,r
    for c in curr['cards']:
        r=s['records'][c['id']];prev=c['requires_card']
        if r['phase'] in ('review1','review7','DONE'):continue
        if prev and 'transfer' not in s['records'][prev]['passed']:break
        return c,r
    return None,None

def current(curr,s,now,adult=False):
    guard(curr,s,now)
    if s['pending']:return {'status':'AWAIT_ADULT_REVIEW','task_id':s['pending']['task_id']}
    c,r=pick(curr,s,now)
    if c is None:
        upcoming=[due(s['records'][x['id']],s['records'][x['id']]['phase']) for x in curr['cards'] if s['records'][x['id']]['phase'] in ('review1','review7')]
        return {'status':'REVIEW_NOT_DUE','due':min(upcoming).isoformat()} if upcoming else {'status':'SCOPED_PILOT_SEQUENCE_COMPLETE','formal_mastery':False}
    p=r['phase'];base={'card':c['id'],'title':c['title'],'phase':p,'channel':channel(c,s),'formal_mastery':False}
    if p=='TEACH':return {**base,'status':'TEACH','words':c['words'],'form':c['form'],'demo':c['demo'],'adult_action':'示範每個詞及構式；逐項確認詞義，不能只勾已閱讀。'}
    if p=='REPAIR':return {**base,'status':'REPAIR','repair':r['repair'],'demo':c['demo'],'adult_action':'先補教，再提供新情境及確認其未超出本卡詞彙/構式。'}
    t=r['fresh_task'] or next(x for x in c['tasks'] if x['stage']==p)
    result={**base,'status':'TASK','task_id':t['id'],'prompt':t['prompt'],'criteria':t['criteria'],'support':'GUIDED' if p.startswith('guided') else 'NO_HINT'}
    if adult:
        result['reference_for_adult']=t['reference']
        if t.get('observation_required'):result['observation_protocol']=t['observation_protocol']
    return result

def mark_taught(curr,s,cid,word_checks,demo_observed,now,observer):
    q=current(curr,s,now);require(q['status']=='TEACH' and q['card']==cid,'not current teaching')
    c=get_card(curr,cid);require(observer.strip() and type(demo_observed) is bool,'adult observation required')
    require(set(word_checks)==set(c['words']) and all(type(v) is bool for v in word_checks.values()),'confirm each word')
    r=s['records'][cid];r['word_checks']=dict(word_checks)
    r['events'].append({'event':'TEACH_OBSERVED','at':now.isoformat(),'channel':channel(c,s),'word_checks':dict(word_checks),'demo_observed':demo_observed,'observer':observer})
    if all(word_checks.values()) and demo_observed:r['taught']=True;r['phase']='guided_full'
    s['last_at']=now.isoformat();return r['phase']

def submit(curr,s,task_id,response,now,hint_used=False,oral_observed=False,observation=None):
    q=current(curr,s,now);require(q['status']=='TASK' and q['task_id']==task_id,'not current task')
    require(type(hint_used) is bool and type(oral_observed) is bool and isinstance(response,str) and response.strip(),'missing response')
    require(q['channel']!='oral' or oral_observed,'oral task requires adult-observed response; text cannot substitute')
    require(q['channel']!='written' or not oral_observed,'written channel cannot claim oral observation')
    r=s['records'][q['card']];require(r['taught'] and all(r['word_checks'].values()),'not taught')
    c=get_card(curr,q['card']); task=r['fresh_task'] or next(x for x in c['tasks'] if x['id']==task_id)
    if task.get('observation_required'):
        keys={'context','answer_modelled','answer_cued'} | ({'communication_outcome'} if c['id']=='C02' else set())
        require(isinstance(observation,dict) and set(observation)==keys,'adult observation fields required')
        require(isinstance(observation['context'],str) and bool(observation['context'].strip()),'record actual context')
        require(type(observation['answer_modelled']) is bool and type(observation['answer_cued']) is bool,'declare answer support')
        if c['id']=='C02':require(observation['communication_outcome'] in ('UNDERSTOOD_AND_REPEATED','NOT_ACHIEVED'),'communication outcome not observed; do not submit for scoring')
        hint_used=hint_used or observation['answer_modelled'] or observation['answer_cued']
    else:require(observation is None,'unexpected observation payload')
    s['pending']={'card':q['card'],'task_id':task_id,'phase':q['phase'],'response':response,'hint_used':hint_used,'oral_observed':oral_observed,'channel':q['channel'],'at':now.isoformat(),'observation':copy.deepcopy(observation)};s['last_at']=now.isoformat()
    return {'status':'AWAIT_ADULT_REVIEW'}

def review(curr,s,criteria,reason,observer,now):
    guard(curr,s,now);p=s['pending'];require(p is not None and observer.strip() and reason.strip(),'review required')
    c=get_card(curr,p['card']);r=s['records'][c['id']];t=r['fresh_task'] or next(x for x in c['tasks'] if x['stage']==p['phase'])
    require(t['id']==p['task_id'] and r['phase']==p['phase'],'review mismatch')
    require(set(criteria)==set(t['criteria']) and all(type(x) is bool for x in criteria.values()),'rubric completeness')
    if c['id']=='C02' and t.get('observation_required'):
        outcome=p['observation']['communication_outcome']
        require(outcome!='NOT_OBSERVED','communication outcome unresolved; keep pending for adult evidence')
        require(criteria['meaning']==(outcome=='UNDERSTOOD_AND_REPEATED'),'meaning rating must match observed communication outcome')
    stage=p['phase'];passed=all(criteria.values()) and (stage.startswith('guided') or not p['hint_used'])
    event={**p,'event':'REVIEWED','criteria':dict(criteria),'reason':reason,'observer':observer,'review_at':now.isoformat(),'passed':passed,'adult_supplied_task':bool(r['fresh_task'])};r['events'].append(event)
    r['fresh_task']=None;s['pending']=None;s['last_at']=now.isoformat()
    if passed:
        r['passed'].append(stage)
        if stage=='transfer':r['transfer_at']=now.isoformat()
        if stage=='review1':r['review1_at']=now.isoformat()
        r['retry_due']=None
        idx=STAGES.index(stage)+1;r['phase']=STAGES[idx] if idx<len(STAGES) else 'DONE'
    else:
        bad=[k for k,v in criteria.items() if not v];r['repair']={'failed_stage':stage,'observed_criteria':bad,'hint_dependency':p['hint_used'] and not stage.startswith('guided'),'suggestions':[c['repair'].get(k,'重新示範該面向，再以新情境確認。') for k in bad] or ['先補教，再逐步撤除提示。'],'status':'HYPOTHESIS_NOT_CAUSAL_DIAGNOSIS'};r['phase']='REPAIR'
    return {'status':r['phase'],'passed':passed,'formal_mastery':False}

def finish_repair(curr,s,cid,prompt,reference,words,forms,observer,scope_confirmed,teaching_observed,now):
    q=current(curr,s,now);require(q['status']=='REPAIR' and q['card']==cid,'not current repair')
    c=get_card(curr,cid);r=s['records'][cid];stage=r['repair']['failed_stage'];old=next(x for x in c['tasks'] if x['stage']==stage)
    require(scope_confirmed is True and teaching_observed is True and observer.strip() and prompt.strip() and reference.strip(),'adult must confirm reteaching and scope/novelty')
    require(set(words)<=set(c['words']) and set(words) and forms==[c['form']],'new task exceeds taught scope')
    require(prompt not in {x['prompt'] for x in c['tasks']} and prompt not in {x.get('prompt') for x in r['events']},'fresh prompt required')
    new={**old,'id':cid+'-adult-'+str(len(r['events'])),'prompt':prompt,'reference':reference,'required_words':words,'required_forms':forms}
    r['events'].append({'event':'REMEDIATION_OBSERVED','at':now.isoformat(),'observer':observer,'prompt':prompt,'reference':reference,'scope_confirmed':True,'form':forms,'words':words,'stage':stage,'repair':r['repair']})
    r['phase']=stage;r['repair']=None;r['fresh_task']=new
    # Preserve delay after a review failure; adult task cannot bypass it.
    if stage in ('review1','review7'):r['retry_due']=(now+timedelta(hours=24)).isoformat()
    s['last_at']=now.isoformat();return stage

def record_parallel(curr,s,note,observer,now):
    guard(curr,s,now);require(note.strip() and observer.strip(),'observation required')
    s['parallel_observations'].append({'node':'F02','note':note,'observer':observer,'at':now.isoformat(),'status':'OPTIONAL_WRITTEN_OBSERVATION_NOT_ORAL_GATE'});s['last_at']=now.isoformat()

def report(curr,s,now):
    guard(curr,s,now);rows=[]
    for c in curr['cards']:
        r=s['records'][c['id']];rows.append({'card':c['id'],'nodes':c['node_ids'],'taught':r['taught'],'channel':channel(c,s),'guided':sum(x in r['passed'] for x in STAGES[:2]),'independent':'independent' in r['passed'],'transfer':'transfer' in r['passed'],'retention':sum(x in r['passed'] for x in STAGES[4:]),'phase':r['phase']})
    if 'C02' in s['records']:
        tracks=[]
        for e in s['records']['C02']['events']:
            if e.get('event')!='REVIEWED':continue
            tracks.append({'task_id':e['task_id'],'stage':e['phase'],'support':'GUIDED_OR_HINTED' if e['phase'].startswith('guided') or e['hint_used'] else 'NO_HINT', 'communication_function':'PASS' if e['criteria']['meaning'] else 'FAIL','target_chunk':'PASS' if e['criteria']['target_form'] else 'FAIL','actual_interaction':(e.get('observation') or {}).get('communication_outcome','NOT_OBSERVED'),'sequence_pass':e['passed']})
        next(x for x in rows if x['card']=='C02')['outcome_tracks']=tracks
    return {'mode':'RESEARCH_ONLY','formal_mastery':False,'cards':rows,'parallel_observations':s['parallel_observations'],'note':'Adult-observed scoped pilot performance; no CEFR or whole-book claim.'}
