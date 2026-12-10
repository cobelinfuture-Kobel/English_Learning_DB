"""Actual browser only. Fixed expectations are generated without invoking the tutor."""
import argparse,datetime,hashlib,json,sys,traceback,zipfile
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
P=Path(__file__).resolve().parent
HTML=P/'V2_R04R1_EnglishTutor.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def put(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def require(x,m):
 if not x:raise AssertionError(m)
def verify_shadow_export(d,tasks):
 sh=d['shadow']
 require(sh['schema']=='V2-R56-SHADOW-1' and sh['shadow_only'] is True and sh['effective'] is False and sh['execution_allowed'] is False and sh['independent_model_claim'] is False,'shadow locks')
 require(len(sh['attempts'])==len(d['attempts']),'shadow attempt count')
 events=[]
 intervention_types={'CUE','EXPAND','MODEL','RECAST','CLARIFY'}
 def keys(x):
  if isinstance(x,dict):
   return set(x).union(*(keys(v) for v in x.values()))
  if isinstance(x,list):
   return set().union(*(keys(v) for v in x))
  return set()
 for i,(rec,a) in enumerate(zip(d['attempts'],sh['attempts']),1):
  aid=f'A{i:04d}';tid=rec['task_id'];t=tasks[tid]
  require(a['attempt_id']==aid and a['task_id']==tid,'shadow attempt identity')
  require(a['effective'] is False and a['status']=='NOT_EVALUATED_NO_PROVIDER' and a['source']=='NONE' and a['model_output'] is None and a['semantic_audit']=='NOT_TESTED','unexpected live model or evaluation claim')
  require(a['baseline']=={k:rec[k] for k in ['meaning','target_form','communication','task_met']},'baseline mismatch')
  prior=[dict(e,relation_to_current_target='RELATED' if e['target_scope']==t['target_scope'] else 'UNKNOWN') for e in events]
  direct='NONE' if rec['assistance_level']=='NONE' else 'MODEL' if rec['assistance_level']=='MODEL' else 'PROMPT'
  h=a['history']
  require(h['attempt_id']==aid and h['task_id']==tid and h['prior_interventions']==prior and h['current_direct_assistance']==direct and h['current_independent']==(direct=='NONE') and h['mastery_claim'] is False,'F02 history')
  q=a['request']
  require(set(q)=={'request_id','task','learner_answer','prior_events','candidate_retests'} and q['request_id']==aid and q['learner_answer']==rec['answer'] and q['prior_events']==prior,'request identity')
  require(q['task']=={k:t.get(k) for k in ['id','prompt','goal','kind','target_scope','referent_known','source_ids','egp_refs','evp_rows']},'request task allowlist')
  ids=[] if t['goal']=='MEANING' else ['R02V','R02'] if tid=='B02' else ['R03','R03A'] if tid=='B03' else [t['probe']] if t.get('probe') else []
  require(q['candidate_retests']==[{k:tasks[r][k] for k in ['id','target_scope','phase']} for r in ids if r in tasks],'candidate scope')
  require(not keys(q).intersection({'model','expected','source_assets','article','noun','adj','container','probe'}),'oracle field in request')
  if rec['behavior'] in intervention_types:
   events.append(dict(event_id='E'+aid,origin_attempt_id=aid,origin_task_id=tid,target_scope=t['target_scope'],intervention_type=rec['behavior'],answer_revealed=rec['behavior'] in {'MODEL','RECAST'},relation_to_current_target='RELATED',source='BASELINE_SELECTED_FEEDBACK',feedback=rec['feedback']))
 require(sh['intervention_events']==events,'F02 event ledger')
 return {'attempts':len(sh['attempts']),'events':len(events)}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--browser',choices=['chrome','msedge','local-chromium'],default='chrome');ap.add_argument('--headless',action='store_true');a=ap.parse_args()
 stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d_%H%M%S_%f');out=P.parent/f'R04R1_UAT_EVIDENCE_{stamp}';out.mkdir();pics=out/'screenshots';pics.mkdir();server=None;errors=[];steps=[];images=[];done=[];planned=0;shadow_checks=[]
 report={'schema':'R04R1-BROWSER-UAT-1','platform':sys.platform,'evidence_type':'SYNTHETIC_BROWSER_QA_NOT_LEARNER','html_sha256':sha(HTML),'plan_sha256':sha(P/'plan.json'),'status':'FAIL_OR_BLOCKED','learner_outcome':'NOT_TESTED','mastery_claim':False,'transfer_claim':False,'started':stamp}
 try:
  for k,v in read(P/'delivery_identity.json').items():require(sha(P/k)==v,'delivery mismatch '+k)
  from playwright.sync_api import sync_playwright
  plan=read(P/'plan.json')['scenarios'];tasks={x['id']:x for x in read(P/'manifest.json')['tasks']};planned=sum(len(s['steps']) for s in plan)
  class Quiet(SimpleHTTPRequestHandler):
   def log_message(self,*a):pass
  server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(P)));Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
  with sync_playwright() as pw:
   opts={'headless':a.headless};opts.update({'executable_path':'/usr/bin/chromium'} if a.browser=='local-chromium' else {'channel':a.browser});browser=pw.chromium.launch(**opts);report['browser_version']=browser.version
   for s in plan:
    sid=s['id'];ctx=browser.new_context(accept_downloads=True,viewport={'width':1100,'height':850},device_scale_factor=1);pg=ctx.new_page();pg.set_default_timeout(7000);page_errors=[];requests=[];pg.on('pageerror',lambda e:page_errors.append(str(e)));pg.on('request',lambda r:requests.append(r.url))
    def loc(id):return pg.locator('#'+id)
    def val(id):return loc(id).inner_text()
    def snap(label):
     f=pics/f'{sid}_{label}.jpg';pg.screenshot(path=str(f),type='jpeg',quality=85,full_page=True,animations='disabled');images.append({'path':str(f.relative_to(out)),'sha256':sha(f),'bytes':f.stat().st_size});return images[-1]['path']
    try:
     pg.goto(base+HTML.name,wait_until='load',timeout=12000);require(loc('answer').is_visible(),'missing answer UI')
     if s['mode']=='MEANING':loc('mode').select_option('MEANING');loc('switchMode').click()
     require(loc('mode').input_value()==s['mode'],'mode mismatch')
     if sid=='R1S01_direct':
      loc('submitAnswer').click();require('作答 0 次' in val('summary'),'blank accepted');snap('blank')
      loc('answer').fill('   ');loc('submitAnswer').click();require(val('error')=='請輸入回答','whitespace accepted');snap('whitespace');loc('answer').fill('')
     if sid=='R1S02_vowel_and_expand':require('目標文法' in val('scene'),'form goal not displayed')
     for i,e in enumerate(s['steps'],1):
      require(val('prompt')==tasks[e['task_id']]['prompt'],f'{sid} {i} prompt mismatch');require(loc('answer').input_value()=='','answer leaked');require(not loc('feedback').is_visible(),'old feedback visible');loc('answer').fill(e['answer']);b=snap(f'{i:03}_before');loc('submitAnswer').click();f=snap(f'{i:03}_feedback');actual=val('feedback');require(actual==e['feedback'],f'{sid} {i} feedback mismatch');require(loc('next').is_visible() and loc('answer').is_disabled() and loc('submitAnswer').is_disabled(),'pending state mismatch')
      row=loc('history').locator('tr').last.locator('td').all_text_contents();require(row==[e[k] for k in ['task_id','answer','meaning','target_form','communication','assistance_level']],'history mismatch');require(loc('metrics').is_visible() and loc('turnType').is_visible(),'feedback metadata missing')
      steps.append({'scenario':sid,'step':i,'expected':e,'actual_feedback':actual,'actual_history':row,'actual_metrics':val('metrics'),'actual_behavior':val('turnType'),'before':b,'feedback_screenshot':f,'pass':True});loc('next').click()
     require(loc('completed').is_visible() and not loc('exercise').is_visible(),'completion mismatch');snap('completed')
     with pg.expect_download() as dl:loc('download').click()
     dst=out/(sid+'_RAW_EXPORT.json');dl.value.save_as(str(dst));d=read(dst);require(d['completed'] and d['mode']==s['mode'] and len(d['attempts'])==len(s['steps']),'export count/state')
     for i,(r,e) in enumerate(zip(d['attempts'],s['steps'])):
      for k,v in e.items():require(r[k]==v,f'{sid} export {i} {k}')
      for k in ['source_ids','egp_refs','evp_rows']:require(r[k]==tasks[r['task_id']][k],f'lineage {k}')
      require(not r['mastery_claim'] and not r['transfer_claim'] and r['delayed_retention']=='NOT_TESTED','unsafe claim')
     require([r['task_id'] for r in d['reviews']]==s['expected_review'],'review list mismatch')
     for id,ids in s['expected_recheck'].items():
      r=next(r for r in d['reviews'] if r['task_id']==id);require(r['original_review']=='PENDING_HUMAN' and [x['task_id'] for x in r['rechecks']]==ids,'recheck linkage wrong')
     shadow_checks.append({'scenario':sid,**verify_shadow_export(d,tasks)})
     if sid=='R1S01_direct':
      pg.once('dialog',lambda d:d.dismiss());loc('reset').click();require(loc('completed').is_visible(),'reset cancel lost progress');snap('reset_cancel')
      pg.once('dialog',lambda d:d.accept());loc('reset').click();require(loc('answer').is_visible() and '作答 0 次' in val('summary'),'reset incorrect');snap('reset_confirm')
      pg.set_viewport_size({'width':390,'height':844});require(pg.evaluate('document.documentElement.scrollWidth <= innerWidth'),'mobile overflow');snap('mobile')
     if sid=='R1S07_dialog_short':
      loc('mode').select_option('FORM');pg.once('dialog',lambda d:d.dismiss());loc('switchMode').click();require(loc('mode').input_value()=='MEANING' and loc('completed').is_visible(),'switch cancel');snap('mode_cancel')
      loc('mode').select_option('FORM');pg.once('dialog',lambda d:d.accept());loc('switchMode').click();require(val('prompt')==tasks['B01']['prompt'] and '作答 0 次' in val('summary'),'switch confirm');snap('mode_confirm')
     require(not page_errors,'page errors '+str(page_errors));require(all(u.startswith(base) or u.startswith('blob:'+base.rstrip('/')) for u in requests),'external request observed');done.append(sid)
    except Exception as ex:
     errors.append({'scenario':sid,'error':str(ex),'traceback':traceback.format_exc(),'page_errors':page_errors,'requests':requests})
     # A navigation-policy block is global. Do not repeat the same blocked launch.
     if 'ERR_BLOCKED_BY_ADMINISTRATOR' in str(ex):break
     try:snap('FAILURE')
     except Exception:pass
    finally:ctx.close()
   browser.close()
  report['status']='PASS_SCOPED_BROWSER_UAT' if len(done)==len(plan) and len(steps)==planned and sum(x['attempts'] for x in shadow_checks)==planned and len(shadow_checks)==len(plan) and not errors else 'FAIL_OR_BLOCKED'
 except Exception as ex:errors.append({'error':str(ex),'traceback':traceback.format_exc()})
 finally:
  if server:server.shutdown();server.server_close()
  report.update(planned_submissions=planned,completed_scenarios=done,verified_submissions=len(steps),screenshots=len(images),shadow_verified_attempts=sum(x['attempts'] for x in shadow_checks),shadow_verified_events=sum(x['events'] for x in shadow_checks),shadow_checks=shadow_checks,errors=errors,screenshot_visual_semantic_audit='PENDING_MODEL_REVIEW',ended=datetime.datetime.now(datetime.timezone.utc).isoformat());put(out/'report.json',report);put(out/'step_log.json',steps);put(out/'screenshot_manifest.json',images)
  archive=out.with_suffix('.zip')
  with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
   for f in sorted(out.rglob('*')):
    if f.is_file():z.write(f,f.relative_to(out))
  print('UPLOAD',archive,'STATUS',report['status'],flush=True)
 return 0 if report['status'].startswith('PASS') else 1
if __name__=='__main__':raise SystemExit(main())
