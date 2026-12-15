import json, re, hashlib, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict, Counter
import argparse
ap=argparse.ArgumentParser(); ap.add_argument('--evp',type=Path,required=True); ap.add_argument('--out',type=Path,required=True); g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--materials',type=Path);g.add_argument('--forms',type=Path);args=ap.parse_args(); OUT=args.out; OUT.mkdir(parents=True,exist_ok=True)
if args.materials:
 data=json.loads(args.materials.read_text(encoding='utf-8')); fields=[v for z in data for v in [z['reading'],z['listening'],z['speaking_context'],z['writing_context']]+[v for t in z['tasks'] for v in [t['prompt'],t['answer']]+t.get('negative_answers',[])]]; forms=sorted(set(w for f in fields for w in re.findall(r"[a-z]+(?:'[a-z]+)?",f.lower())))
else: forms=args.forms.read_text().split()
assert len(forms)==len(set(forms)) and forms==sorted(forms)
(OUT/'forms.txt').write_text(' '.join(forms)+'\n',encoding='utf-8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
file=args.evp; ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(file) as z:
 strings=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))]
 root=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
 idx=defaultdict(list)
 for r in root.find('m:sheetData',ns):
  cells={}
  for c in r:
   v=c.findtext('m:v',namespaces=ns)
   if v is not None: cells[re.sub(r'\d','',c.get('r'))]=strings[int(v)] if c.get('t')=='s' else v
  if cells.get('C') in {'A1','A2','B1','B2','C1','C2'} and cells.get('A'): idx[cells['A'].casefold()].append({'row':int(r.get('r')),'level':cells['C'],'pos':cells.get('D'),'guideword':cells.get('B')})
# Explicit reviewer candidates, not unconditional stemming: retain alternatives (e.g. leaves/leave).
maptext='''agrees=agree am=be are=be asking=ask asks=ask birds=bird books=book boxes=box carrying=carry children=child cleans=clean closed=close counting=count cups=cup describing=describe desks=desk does=do doesn't=do+not doing=do don't=do+not drawing=draw|drawing draws=draw eating=eat eats=eat feeds=feed feeling=feel|feeling feelings=feeling|feel finished=finish|finished finishes=finish getting=get giraffes=giraffe gives=give hands=hand has=have he's=he+be|he+have helping=help helps=help i'm=i+be introducing=introduce is=be isn't=be+not it's=it+be|it+have jobs=job leaves=leaf|leave let's=let+us looking=look making=make meeting=meet|meeting names=name needs=need opening=open|opening opens=open pencils=pencil penguins=penguin pictures=picture plants=plant plates=plate reading=read|reading reads=read requesting=request required=require responding=respond says=say sees=see sends=send sentences=sentence setting=set|setting shared=share shows=show starters=starter supported=support takes=take taking=take thanks=thank|thanks things=thing trusted=trust try=try using=use uses=use wants=want washes=wash washing=wash|washing watering=water waters=water writing=write|writing actions=action'''
manual=dict(x.split('=',1) for x in maptext.split()); names=set('ali amy anna bea ben dan ella eva jo kim leo lily max mia nina sam tim tom'.split())
# May appears both as a modal and a character name in the lowercased corpus; mark ambiguous.
records=[]
for w in forms:
 if w in names or (w.endswith("'s") and w[:-2] in names): mode='PROPER_NAME_CANDIDATE'; cand=[]
 elif w.endswith("'s") and w not in manual: mode='POSSESSIVE_CANDIDATE';cand=[w[:-2]]
 elif w in manual: mode='MORPHOLOGY_OR_CONTRACTION_CANDIDATE';cand=manual[w].split('|')
 elif w=='may':mode='PROPER_NAME_OR_MODAL';cand=['may']
 else:mode='DIRECT_BASE_CANDIDATE';cand=[w]
 # retain exact candidate alongside manually proposed base, where applicable
 if w in idx and mode=='MORPHOLOGY_OR_CONTRACTION_CANDIDATE' and w not in cand:cand.append(w)
 evidence={v:{part:idx.get(part,[]) for part in v.split('+')} for v in cand}
 # Any candidate having an A1 option is not proof that actual usage is A1.
 complete=[v for v,parts in evidence.items() if all(parts.values())]
 a1=[v for v in complete if all(any(x['level']=='A1' for x in rows) for rows in evidence[v].values())]
 status='NAME_CANDIDATE' if mode=='PROPER_NAME_CANDIDATE' else 'HAS_A1_OPTION' if a1 else 'MATCH_NO_ALL_A1_OPTION' if complete else 'NO_COMPLETE_MATCH'
 records.append({'form':w,'mode':mode,'candidates':cand,'evidence':evidence,'status':status,'context_sense_verified':False})
report={'schema':'AR04-LEXICAL-CANDIDATE-v1','input_mode':'materials_json' if args.materials else 'verified_forms_transfer','materials_sha256':sha(args.materials) if args.materials else None,'evp_sha256':sha(file),'sheet':'total(15696)','forms_sha256':sha(OUT/'forms.txt'),'unique_forms':len(forms),'counts':dict(Counter(r['status'] for r in records)),'modes':dict(Counter(r['mode'] for r in records)),'records':records,'scope':'surface-form inventory; candidate lemma and source rows only; context sense not globally verified; teacher/student instruction separation pending per occurrence'}
(OUT/'lexical_candidates.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print('SUMMARY',report['counts'],report['modes'],report['evp_sha256']);print('UNMATCHED',[(r['form'],r['candidates']) for r in records if r['status']=='NO_COMPLETE_MATCH']);print('NO_A1',[(r['form'],r['candidates']) for r in records if r['status']=='MATCH_NO_ALL_A1_OPTION']);
for word in ['wash','soap','can','pass','have','before','after','address','hand','leaves','leaf','leave','ready','finished','finish','meeting','meet','plan','gate','entrance','spoon','plate','please','help','know','art','cup','place','practice','share','wait','give','use','get','bring','put','sad','happy','light','book','glass']:
 print(word,[(r['row'],r['level'],r['guideword'],r['pos']) for r in idx.get(word,[])])
