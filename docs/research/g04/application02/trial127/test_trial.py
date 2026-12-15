"""Synthetic Chromium QA. Fake microphone, never learner evidence."""
import functools, http.server, json, os, threading, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

def test(root):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    report={}; errors=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get('MR127_BROWSER') or ('/usr/bin/chromium' if os.name!='nt' else r'C:\Program Files\Google\Chrome\Application\chrome.exe'),headless=True,args=['--no-sandbox','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
            page=browser.new_page(accept_downloads=True); page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(f'http://127.0.0.1:{server.server_port}/'); page.fill('#alias','QA_SYNTHETIC');page.select_option('#prior','none_reported');page.click('#start')
            for i in range(32):
                item=page.locator('#progress').inner_text().split(' · ')[1]; skill=item[-1]
                if skill in 'LR':
                    page.locator('.choice').first.click()
                    if skill=='L':
                        assert page.locator('#submit').is_disabled(); assert page.locator('#material').inner_text()==''
                        # Synthetic transport/end-event test, not a listening trial.
                        page.locator('audio').evaluate('(a)=>{a.playbackRate=16; a.play()}');page.wait_for_function("document.querySelector('audio').duration>0")
                        page.locator('audio').evaluate('(a)=>{a.currentTime=a.duration-0.2}')
                        page.wait_for_function("!document.getElementById('submit').disabled")
                elif skill=='S':
                    page.click('#record');page.wait_for_function("!document.getElementById('stop').disabled");page.wait_for_timeout(350);page.click('#stop');page.wait_for_function("!document.getElementById('submit').disabled")
                else: page.fill('#writing','Synthetic QA response; not a learner answer.')
                assert page.locator('#review').is_hidden();page.click('#submit')
            assert page.locator('#review').is_visible();assert page.locator('#results h3').count()==32
            page.locator('#results select').first.select_option(label='1 — partial')
            with page.expect_download() as dl: page.click('#export')
            obj=json.loads(Path(dl.value.path()).read_text(encoding="utf-8")); at=obj['attempts']; assert len(at)==32 and len({x['item_id'] for x in at})==32 and obj['session']['kind']=='engineering';assert not obj['mastery_claim'];assert sum(x['same_context_prior_exposure'] for x in at)==24;assert sum(x['independent_context_observation_candidate'] for x in at)==0
            assert all(x['response']['bytes']>0 for x in at if x['skill']=='S');assert all(x['completed_plays']>0 for x in at if x['skill']=='L');assert sum(x['starter_exposure']>0 for x in at if x['skill']=='S')==4
            assert sum('choice_correct' in x for x in obj['scores'].values())==16
            assert any(v['rating']=='1 — partial' for x in obj['scores'].values() for v in x.get('rubric',{}).values())
            report.update(full_practice_items=32,synthetic_recordings=8,synthetic_listening_ended_events=8,exposed_context_attempts=24,independent_claims=0,export_schema=obj['schema'],lr_scores=16,manual_rating_export=True)
            page.reload();page.fill('#alias','QA_SKIP');page.select_option('#mode','R');page.select_option('#kind','learner');page.once('dialog',lambda d:d.accept());page.click('#start');assert page.locator('#setup').is_visible();page.select_option('#kind','engineering');page.click('#start');page.click('#skip');assert page.locator('#progress').inner_text().startswith('2 / 8');report.update(learner_confirmation_gate=True,single_skill_mode=True,skip=True)
            browser.close()
        assert not errors,errors
        report.update(status='PASS_SCOPED_SYNTHETIC_BROWSER',browser='Chromium',page_errors=errors,learner_tests=0,formal_application_acceptance=0)
        return report
    finally: server.shutdown(); server.server_close()
if __name__=='__main__': print(json.dumps(test(Path(sys.argv[1])),indent=2))
