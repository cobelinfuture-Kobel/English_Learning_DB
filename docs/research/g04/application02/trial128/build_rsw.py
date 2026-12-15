"""MR128: narrow successor of the verified FIX01 package, no listening fallback."""
import hashlib, json, re, sys, zipfile
from pathlib import Path
PIN='d72a55337d1de64c8159e6e8f11e0cd3d3a308e7de81007e11bc39988b2d4226'
OVERLAY='d07084ce323f7dd64f4c7b31786ddebc5b7abb13c2da7f1c149ea7d979b5ca26'
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok, msg):
    if not ok: raise ValueError(msg)
def build(src,out):
    require(sha(src.read_bytes())==PIN,'FIX01 archive identity')
    with zipfile.ZipFile(src) as z:
        require(z.testzip() is None,'CRC'); overlay=z.read('trial/MR126_overlay.json'); require(sha(overlay)==OVERLAY,'overlay identity')
        old=json.loads(overlay); h=z.read('trial/index.html').decode('utf-8')
        m=re.search(r'const D=(.*?); const \$=',h); d=json.loads(m.group(1)); require(set(d['items'])==set(old['items'])==set(d['keys']),'item identities')
        for k,v in d['items'].items():
            require(v['prompt']==old['items'][k]['prompt'] and d['keys'][k]['answer']==old['items'][k]['answer'] and v['successor_context_sha256']==old['items'][k]['successor_context_sha256'],'content identity')
        pending=sorted(k for k in d['items'] if k.endswith('-L'))
        for k in pending: del d['items'][k]; del d['keys'][k]
        require(len(pending)==8 and len(d['items'])==24 and all('audio' not in v for v in d['items'].values()),'RSW scope')
        h=h[:m.start(1)]+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+h[m.end(1):]
        changes=[('MR127 / Research only.','MR128 / Listening deferred; 24 R/S/W items. Research only.'),('Practice / all 32 (exposure tracked)','Practice / 24 R/S/W (exposure tracked)'),('<option value="L">Listening / 8</option>',''),('Synthetic listening audio needs human review before learner use.','Listening is unavailable; no listening score is assigned.'),('Supervisor confirms consent and listening audio review if applicable.','Supervisor confirms consent for this session and any speaking recording.'),('L/R: exact choice only. S/W: manual rubric, no automated grammar score.','R: exact choice only. S/W: manual rubric, no automated grammar score. 0 = not demonstrated; 1 = partly correct; 2 = demonstrated in the response; NOT_ASSESSED = insufficient evidence. Score meaning and required form separately where possible; do not penalize equivalent wording.'),('independent_context_observation_candidate:!skipped','independent_context_observation_candidate:session.kind===\'learner\'&&!skipped'),("schema:'MR127_RESPONSE_V1'","schema:'MR128_RESPONSE_V1',listening_status:'AUDIO_PENDING',listening_assessed:0"),("'MR127_'+session.session_id","'MR128_'+session.session_id"),("source_sha256:D.source_sha256};ids=","source_sha256:D.source_sha256};if(!['practice','R','S','W'].includes(session.mode))return alert('Unavailable mode');ids=")]
        for a,b in changes:
            require(h.count(a)==1,'patch identity: '+a); h=h.replace(a,b)
        require(out.resolve()!=src.resolve(),'no input overwrite'); out.mkdir(parents=True,exist_ok=True)
        require(not (out/'audio').exists(),'rejected audio directory present')
        (out/'index.html').write_bytes(h.encode('utf-8')); (out/'MR126_overlay.json').write_bytes(overlay)
        report={'decision':'MR128','source_archive_sha256':PIN,'source_overlay_sha256':OVERLAY,'active_items':sorted(d['items']),'deferred_items':{k:'AUDIO_PENDING' for k in pending},'user_reported_generated_audio':5,'received_new_audio':0,'new_items':0,'prior_browser_QA':'PASS_SCOPED_FIX01_ONLY','learner_tests':0,'formal_application_acceptance':0,'files':{k:sha((out/k).read_bytes()) for k in ('index.html','MR126_overlay.json')}}
        (out/'manifest.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8'); return report
if __name__=='__main__':
    print(json.dumps(build(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
