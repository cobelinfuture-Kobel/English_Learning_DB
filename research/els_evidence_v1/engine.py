"""Research-only grammar assessment; no formal admission."""
import re
from datetime import datetime, timezone, timedelta

STAGES = ('recognition','comprehension','retrieval','production','transfer','day1','day7')
DELAYS = {'day1':24, 'day7':144}

def norm(s):
    return re.sub(r'[.!?]+$', '', ' '.join(s.strip().lower().split()))

def start(bank, ability, now):
    spec = bank['abilities'][ability]
    if bank.get('mode') != 'RESEARCH_ONLY' or spec.get('canonical_admission') is not False or spec.get('gate') != 'HOLD_R07_MEMBERSHIP_NOT_VERIFIED':
        raise ValueError('Research gate rejected')
    return {'ability':ability,'version':bank['version'],'stage':0,'round':0,'position':0,'attempts':[],'anchor':None,'started':now.isoformat(),'status':'ACTIVE','pending':None}

def current(bank, state, now):
    if state['version'] != bank['version'] or bank.get('mode') != 'RESEARCH_ONLY' or bank['abilities'][state['ability']].get('canonical_admission') is not False or bank['abilities'][state['ability']].get('gate') != 'HOLD_R07_MEMBERSHIP_NOT_VERIFIED':
        raise ValueError('Version or gate rejected')
    if state['status'] != 'ACTIVE': return {'status':state['status']}
    if state.get('pending'): return {'status':'PENDING_REVIEW'}
    stage = STAGES[state['stage']]
    if stage in DELAYS:
        if not state['anchor']: raise ValueError('Missing transfer anchor')
        due = datetime.fromisoformat(state['anchor']) + timedelta(hours=DELAYS[stage])
        if now < due: return {'status':'NOT_DUE','due':due.isoformat()}
    items = bank['abilities'][state['ability']]['items'][stage][state['round']]
    item = items[state['position']]
    return {'status':'QUESTION','stage':stage,'item':{k:v for k,v in item.items() if k not in ('answer','diagnosis')}}

def submit(bank, state, item_id, answer, now, *, hint_used=False, review=None):
    q = current(bank,state,now)
    if q['status'] != 'QUESTION' or q['item']['id'] != item_id: raise ValueError('Not current question')
    stage = q['stage']; spec = bank['abilities'][state['ability']]
    item = spec['items'][stage][state['round']][state['position']]
    exact = norm(answer) == norm(item['answer'])
    # Free text mismatches are not automatically grammatical errors. Human review is separate.
    if stage in ('production','transfer','day1','day7') and not exact and review not in ('ACCEPT','REJECT'):
        state['pending']={'id':item_id,'response':answer,'hint_used':hint_used,'at':now.isoformat()}
        return {'status':'REVIEW_REQUIRED','note':'Adult assessor must review the locked original response. No automatic failure.'}
    if review is not None and stage not in ('production','transfer','day1','day7'): raise ValueError('Review not allowed on fixed-response item')
    correct = exact or review == 'ACCEPT'
    passed = correct and not hint_used
    a={'id':item_id,'stage':stage,'round':state['round'],'response':answer,'correct':correct,'hint_used':hint_used,'pass':passed,'review':review,'at':now.isoformat(),'diagnosis':None if correct else item['diagnosis']}
    state['attempts'].append(a);state['position']+=1
    result={'status':'RECORDED','correct':correct,'reference':item['answer'],'diagnosis':a['diagnosis']}
    if state['position'] == len(spec['items'][stage][state['round']]):
        group=[x for x in state['attempts'] if x['stage']==stage and x['round']==state['round']]
        if all(x['pass'] for x in group):
            if stage in ('transfer','day1'): state['anchor']=now.isoformat()
            state['stage']+=1;state['position']=0;state['round']=0
            if state['stage']==len(STAGES):state['status']='SCOPED_TEXT_RETENTION_PASS'
            result['next']='STAGE_PASS'
        elif state['round']==0 and len(spec['items'][stage])>1:
            state['round']=1;state['position']=0;result['next']='REMEDIATION_THEN_FRESH_FORM'
            if stage in DELAYS: state['anchor']=now.isoformat()
        else:
            state['status']='NEEDS_MORE_VALIDATED_ITEMS';result['next']=state['status']
    return result


def resolve_review(bank,state,decision,now):
    pending=state.get('pending')
    if not pending or decision not in ('ACCEPT','REJECT'): raise ValueError('No valid pending review')
    state['pending']=None
    try:
        return submit(bank,state,pending['id'],pending['response'],now,hint_used=pending['hint_used'],review=decision)
    except Exception:
        state['pending']=pending
        raise
