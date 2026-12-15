"""MR128 browser QA: synthetic only; no listening or learner claims."""
import functools, http.server, json, os, threading, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

def test(root):
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    errors=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get('MR127_BROWSER') or ('/usr/bin/chromium' if os.name!='nt' else r'C:\Program Files\Google\Chrome\Application\chrome.exe'),headless=True,args=['--no-sandbox','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
            page=browser.new_page(accept_downloads=True); page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(f'http://127.0.0.1:{server.server_port}/'); page.fill('#alias','QA_SYNTHETIC'); page.select_option('#prior','none_reported'); assert page.locator('#mode option').count()==4; page.click('#start')
            for i in range(24):
                item=page.locator('#progress').inner_text().split(' · ')[1]; skill=item[-1]; assert skill in 'RSW'; assert page.locator('#material audio').count()==0
                if skill=='R': page.locator('.choice').first.click()
                elif skill=='S':
                    page.click('#record');page.wait_for_function("!document.getElementById('stop').disabled");page.wait_for_timeout(350);page.click('#stop');page.wait_for_function("!document.getElementById('submit').disabled")
                else: page.fill('#writing','Synthetic QA only.')
                assert page.locator('#review').is_hidden();page.click('#submit')
            assert page.locator('#results h3').count()==24
            page.locator('#results select').first.select_option(label='1 — partial')
            with page.expect_download() as dl: page.click('#export')
            obj=json.loads(Path(dl.value.path()).read_text(encoding='utf-8')); at=obj['attempts']; assert len(at)==24 and len({x['item_id'] for x in at})==24
            assert obj['schema']=='MR128_RESPONSE_V1' and obj['listening_assessed']==0 and obj['listening_status']=='AUDIO_PENDING' and not obj['mastery_claim'] and not obj['formal_application_acceptance']
            assert sum(x['same_context_prior_exposure'] for x in at)==16 and not any(x['independent_context_observation_candidate'] for x in at)
            assert all(x['response']['bytes']>0 for x in at if x['skill']=='S') and sum(x['starter_exposure']>0 for x in at if x['skill']=='S')==4
            assert sum('choice_correct' in x for x in obj['scores'].values())==8
            assert any(v['rating']=='1 — partial' for x in obj['scores'].values() for v in x.get('rubric',{}).values())
            page.reload();page.fill('#alias','QA_SINGLE');page.select_option('#mode','R');page.select_option('#prior','none_reported');page.select_option('#kind','learner');page.once('dialog',lambda d:d.accept());page.click('#start');assert page.locator('#setup').is_visible();page.select_option('#kind','engineering');page.click('#start');page.locator('.choice').first.click();page.click('#submit');page.click('#skip')
            with page.expect_download() as dl: page.click('#checkpoint')
            partial=json.loads(Path(dl.value.path()).read_text(encoding='utf-8'));assert len(partial['attempts'])==2 and partial['attempts'][1]['skipped'] and not partial['complete'] and not any(x['independent_context_observation_candidate'] for x in partial['attempts']) and not partial['scores']
            browser.close()
        assert not errors,errors
        return {'status':'PASS_SCOPED_SYNTHETIC_BROWSER','items':24,'R_scores':8,'fake_recordings':8,'listening_assessed':0,'exposed_context_attempts':16,'single_skill_engineering_independent_claims':0,'skip_and_partial_export':True,'consent_gate':True,'page_errors':errors,'learner_tests':0,'formal_application_acceptance':0}
    finally: server.shutdown();server.server_close()
if __name__=='__main__': print(json.dumps(test(Path(sys.argv[1])),indent=2))
