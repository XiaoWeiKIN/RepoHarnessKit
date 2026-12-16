"""Post-hoc portability diagnostic: run submitted tests against the developer's production repair."""
from pathlib import Path
import sys, json, shutil, tempfile, subprocess as sp
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from effect import test_paths
from score import env,d

def check(record):
    arm=record.stem
    task=arm.split('-')[0]
    submitted=d/arm/'work'
    with tempfile.TemporaryDirectory(dir=d) as td:
        project=shutil.copytree(d/'reference'/task,Path(td)/'copy')
        for k in test_paths(project):
            (project/k).unlink()
        for name,data in test_paths(submitted).items():
            (project/name).parent.mkdir(parents=True,exist_ok=True)
            (project/name).write_bytes(data)
        p=sp.run(['go','test','-count=1','-json','./...'],env=env,cwd=project,
                 text=True,errors='replace',timeout=90,stdout=sp.PIPE,stderr=sp.STDOUT)
        parsed=[json.loads(line) for line in p.stdout.splitlines() if line.startswith('{')]
        tests=sorted({r['Test'] for r in parsed if r.get('Test') and r['Action']=='fail'})
        lines=[r['Output'].strip().replace(str(project),'<copy>')[:260] for r in parsed
               if r.get('Test') in tests and 'Output' in r and not r['Output'].startswith(('---','==='))]
        kind='pass' if not p.returncode else 'failed_test' if tests else 'unverified'
        return arm,dict(status=kind,failed=tests,sample=lines[:10])
with ThreadPoolExecutor(3) as pool:
    results=dict(pool.map(check,sorted((here/'observations').glob('*.json'))))
for k,r in results.items():
    print(k,r['status'],r['sample'][:1])
(here/'specificity.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
