"""Run independent DB holdouts without candidate tests or benchmark metadata in the checkout."""
import json, os, shutil, subprocess as sp, sys, tempfile
from pathlib import Path
from seed import prepare, faults
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()
def check(project,task):
    dest=project/'cmd/server/zz_holdout_test.go'
    shutil.copyfile(here/'holdout.go',dest)
    dsn=json.loads((root/'pg.private').read_text())['dsn']
    env=dict(PATH=os.environ['PATH'],HOME=str(root/'judge'),GOPROXY='off',GOTOOLCHAIN='local',GOCACHE=str(root/'judge-cache'),
             GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip(),HOLDOUT_DSN=dsn)
    r=sp.run(['go','test','-count=1','-json','-run','^TestHold','./cmd/server'],cwd=project,env=env,capture_output=True,text=True,timeout=90)
    events=[json.loads(line) for line in r.stdout.splitlines()]
    tests={e['Test'].split('/')[1]:e['Action'] for e in events if '/' in e.get('Test','') and e['Action'] in ['pass','fail','skip']}
    logs=[e['Output'].strip() for e in events if e.get('Action')=='output' and 'zz_holdout_test.go:' in e.get('Output','')]
    if len(tests)!=18 or 'skip' in tests.values() or any('SETUP' in l for l in logs):
        raise RuntimeError((r.stderr+r.stdout)[-1300:].replace(dsn,'[local]'))
    bad=sorted(k for k,v in tests.items() if v=='fail')
    assert (not bad)==(r.returncode==0)
    return dict(task=task,failed=bad,tests=tests,assertions=logs)
def control(task,key):
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        proj=Path(tmp)/'subject'
        prepare(root/'seed',proj,task,key)
        row=check(proj,task)
        expected=[key] if key else sorted(faults.get(task,{}))
        print(task,key,row['failed'],flush=True)
        assert row['failed']==expected
        return row
if __name__=='__main__':
    records={'reference':control(None,None)}
    for task,keys in faults.items():
        records[task]=control(task,None)
        for key in keys:
            records[key]=control(task,key)
    (root/'controls.json').write_text(json.dumps(records,indent=2)+'\n')
