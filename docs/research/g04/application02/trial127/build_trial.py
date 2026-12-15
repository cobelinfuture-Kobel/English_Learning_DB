"""MR127: bounded local research trial, no learner or mastery claims."""
import hashlib,json,random,subprocess,sys,wave,shutil
from pathlib import Path
PIN='d07084ce323f7dd64f4c7b31786ddebc5b7abb13c2da7f1c149ea7d979b5ca26'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def build(source,out):
    assert sha(source)==PIN,'unapproved overlay'
    j=json.loads(source.read_text(encoding='utf-8')); items=j['items']; assert len(items)==32 and len(j['contexts'])==8
    out.mkdir(parents=True,exist_ok=True); (out/'audio').mkdir(exist_ok=True)
    public={}; keys={}; audio={}
    positions={}
    for skill in "LR":
        group=sorted(k for k in items if k.endswith("-"+skill)); pos=[0]*4+[1]*4; random.Random("MR127-"+skill).shuffle(pos); positions.update(zip(group,pos))
    for k,x in sorted(items.items()):
        assert not x['canonical_admission'] and not x['formal_application_acceptance']
        public[k]={a:x[a] for a in ('id','skill','prompt','evidence_scope','successor_context_sha256')}
        keys[k]={'answer':x['answer'],'rubric':x.get('rubric',[])}
        if x['skill'] in 'LR':
            opts=[x['answer'],x['wrong']]; public[k]['choices']=opts if positions[k]==0 else opts[::-1]
        if x['skill']=='L':
            p=out/'audio'/f'{k}.wav'; subprocess.run(['espeak','-v','en-us','-s','135','-w',str(p),x['script']],check=True)
            with wave.open(str(p),'rb') as w:
                duration=w.getnframes()/w.getframerate(); assert 5<duration<60 and w.getnchannels()==1 and w.getsampwidth()==2
                audio[k]={'sha256':sha(p),'duration_seconds':round(duration,3),'sample_rate':w.getframerate(),'script_sha256':hashlib.sha256(x['script'].encode()).hexdigest(),'engine':'eSpeak en-us 135 wpm','human_audio_review':'PENDING'}
            public[k]['audio']=f'audio/{k}.wav'
        if x['skill']=='R': public[k]['passage']=x['passage']
        if x['skill'] in 'SW':
            f=x['fact_card']; card={'name':f['name'],'place':f['location'],'feeling':f['state'],'now':f['current']}
            if x['skill']=='W': card.update(every_day=f['habit'],not_every_day=f['not_daily'],not_now=f['not_current'])
            public[k]['card']=card; public[k]['starters']=x.get('guided_starters',[])
    assert len(audio)==8
    template=Path(__file__).with_name('trial.html').read_text(encoding='utf-8')
    (out/'index.html').write_text(template.replace('__TRIAL_DATA__',json.dumps({'items':public,'keys':keys,'source_sha256':PIN},ensure_ascii=False).replace('</','<\\/')),encoding='utf-8')
    shutil.copyfile(source,out/'MR126_overlay.json')
    manifest={'decision':'MR127','source_sha256':PIN,'item_count':32,'audio':audio,'audio_human_verified':0,'learner_trials':0,'formal_application_acceptance':0,'files':{str(p.relative_to(out)):sha(p) for p in sorted(out.rglob('*')) if p.is_file() and p.name!='manifest.json'}}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n',encoding='utf-8')
if __name__=='__main__': build(Path(sys.argv[1]),Path(sys.argv[2]))
