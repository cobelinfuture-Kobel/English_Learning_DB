from pathlib import Path
import subprocess,tempfile,shutil,json,sys,hashlib
P=Path(__file__).resolve().parent
def run(args,cwd):
 r=subprocess.run(args,cwd=cwd,text=True,encoding='utf-8',capture_output=True)
 if r.returncode:raise RuntimeError(r.stdout+'\n'+r.stderr)
 return r.stdout
with tempfile.TemporaryDirectory() as td:
 d=Path(td)
 for a,b in [('legacy_engine.js','engine.js'),('legacy_manifest.json','manifest.json'),('legacy_plan.json','plan.json'),('legacy_tests.js','tests.js'),('check_plan.js','check_plan.js')]:shutil.copyfile(P/a,d/b)
 l=json.loads(run(['node','tests.js'],d));m=json.loads(run(['node','check_plan.js'],d))
n=json.loads(run(['node','tests.js'],P));a=json.loads(run(['node','check_plan_r1.js'],P))
print(json.dumps({'legacy_unit':[l['passed'],l['total']],'legacy_matrix':[m['checked'],m['planned']],'successor':[n['passed'],n['total']],'historical_score_cases':n['historical_score_cases'],'intentional_score_deltas':len(n['intentional_score_deltas']),'new_matrix':[a['checked'],a['planned']],'scenarios':a['scenarios'],'status':'PASS_SCOPED_ENGINE_ONLY'},indent=2))
