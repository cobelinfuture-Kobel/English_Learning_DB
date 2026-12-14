"""MR127 FIX02: local neural TTS audition only; no trial audio replacement."""
import argparse, hashlib, html, importlib.metadata as md, json, os, sys, time, urllib.request, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PIN='d07084ce323f7dd64f4c7b31786ddebc5b7abb13c2da7f1c149ea7d979b5ca26'
KBASE='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/'
PBASE='https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def source():
    p=ROOT/'MR126_overlay.json'; require(sha(p)==PIN,'overlay hash mismatch')
    return json.loads(p.read_text(encoding='utf-8'))['items']['B01-L']['script']
def asset(url,p):
    if not p.exists():
        p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_suffix(p.suffix+'.part')
        print('Downloading',p.name,flush=True)
        try:
            with urllib.request.urlopen(url,timeout=90) as r,tmp.open('wb') as f:
                while chunk:=r.read(1024*1024): f.write(chunk)
            require(tmp.stat().st_size>0,'empty download'); tmp.replace(p)
        finally:
            if tmp.exists(): tmp.unlink()
    return {'url':url,'sha256':sha(p),'bytes':p.stat().st_size}
def wavinfo(p):
    import array
    with wave.open(str(p),'rb') as w:
        n=w.getnframes(); rate=w.getframerate(); require(w.getsampwidth()==2 and w.getnchannels()==1 and 3<n/rate<90,'invalid WAV')
        a=array.array('h',w.readframes(n));
        if sys.byteorder!='little': a.byteswap()
        peak=max(map(abs,a)); require(peak>100,'silent WAV')
        return {'sha256':sha(p),'seconds':round(n/rate,3),'sample_rate':rate,'peak':peak,'clipped_samples':sum(abs(v)>=32767 for v in a)}
def index(report):
    rows=[]
    for k,v in sorted(report['samples'].items()):
        rows.append(f'<section><h2>{html.escape(k)}</h2><audio controls preload="metadata" src="{html.escape(k)}.wav"></audio><p>{html.escape(str(v.get("seconds")))} s</p></section>')
    (ROOT/'samples'/'index.html').write_text('<!doctype html><meta charset="utf-8"><title>MR127 TTS audition</title><style>body{font:17px system-ui;max-width:840px;margin:24px auto;padding:12px}section{border:1px solid #ccc;padding:12px;margin:10px 0}audio{width:100%}</style><h1>MR127 TTS audition — adult review only</h1><p>'+html.escape(source())+'</p><p>Compare standalone WAV and browser playback. Report clarity, continuity, negatives and preferred ID. Do not use for learner assessment.</p>'+''.join(rows),encoding='utf-8')
def run(engine):
    text=source(); out=ROOT/'samples'; out.mkdir(exist_ok=True); models=ROOT/'models'; rp=out/'report.json'
    report=json.loads(rp.read_text(encoding='utf-8')) if rp.exists() else {'overlay_sha256':PIN,'text':text,'samples':{},'engines':{},'human_review':'PENDING','learner_tests':0}
    require(report['overlay_sha256']==PIN and report['text']==text,'report identity')
    report['samples']['00_espeak_rejected']=wavinfo(out/'00_espeak_rejected.wav')
    os.environ['ONNX_PROVIDER']='CPUExecutionProvider'
    # Clear old candidates from report before a rerun; no fallback to eSpeak.
    report['samples']={k:v for k,v in report['samples'].items() if not k.startswith(engine+'_')}
    report['engines'][engine]={'status':'RUNNING'}
    def save():
        rp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); index(report)
    save()
    try:
        if engine=='kokoro':
            from kokoro_onnx import Kokoro
            import soundfile as sf
            model=models/'kokoro-v1.0.onnx'; voices=models/'voices-v1.0.bin'
            assets=[asset(KBASE+p.name,p) for p in (model,voices)]
            synth=Kokoro(str(model),str(voices)); pkg=md.version('kokoro-onnx')
            for voice in ('af_heart','am_michael'):
                for speed in (1.0,0.9):
                    k=f'kokoro_{voice}_{speed:.1f}'; p=out/(k+'.wav'); t=time.perf_counter()
                    samples,rate=synth.create(text,voice=voice,speed=speed,lang='en-us')
                    sf.write(str(p),samples,rate,subtype='PCM_16'); report['samples'][k]={**wavinfo(p),'voice':voice,'speed':speed,'generate_seconds':round(time.perf_counter()-t,3)}; save()
        else:
            from piper import PiperVoice, SynthesisConfig
            assets=[]; pkg=md.version('piper-tts')
            for voice in ('amy','ryan'):
                name=f'en_US-{voice}-medium.onnx'; p=models/name; cfg=models/(name+'.json')
                assets.extend(asset(PBASE+voice+'/medium/'+f.name,f) for f in (p,cfg))
                synth=PiperVoice.load(str(p),config_path=str(cfg),use_cuda=False)
                for speed in (1.0,0.9):
                    k=f'piper_{voice}_{speed:.1f}'; dest=out/(k+'.wav'); t=time.perf_counter()
                    with wave.open(str(dest),'wb') as f: synth.synthesize_wav(text,f,syn_config=SynthesisConfig(length_scale=1/speed))
                    report['samples'][k]={**wavinfo(dest),'voice':voice,'speed':speed,'generate_seconds':round(time.perf_counter()-t,3)}; save()
        report['engines'][engine]={'status':'PASS_FILE_QA_ONLY','package_version':pkg,'assets':assets}; save()
    except Exception as e:
        report['engines'][engine]={'status':'HOLD','error':repr(e)}; save(); raise
    print('Open samples/index.html. Human review remains pending.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('engine',choices=['kokoro','piper','check']); a=ap.parse_args()
    if a.engine=='check': print(json.dumps({'text':source(),'baseline':wavinfo(ROOT/'samples'/'00_espeak_rejected.wav'),'neural_generation':'NOT_RUN'},ensure_ascii=False,indent=2))
    else: run(a.engine)
