"""Blind acceptance uses pristine developer tests at the repair revision."""
import json, os, subprocess as sp, shutil, tempfile, sys
from pathlib import Path
from broker import source, digest
here=Path(__file__).resolve().parent
d=Path(sys.argv[1]).resolve()
queries=json.loads((here/'queries.json').read_text())
env=dict(HOME=str(d/'judge'),GOCACHE=str(d/'judge-cache'), PATH=os.environ['PATH'], GOPROXY='off',
         GOFLAGS='-mod=vendor',GOWORK='off',GOTOOLCHAIN='local',
         GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip())

def suite(path):
    p=sp.run(['go','test','-count=1','./...'],env=env,cwd=path,text=True,errors='replace',
             timeout=100,stdout=sp.PIPE,stderr=sp.STDOUT)
    return dict(exit=p.returncode,output=p.stdout.replace(str(path),'<copy>')[:2400])

def judge(task,work):
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        path=shutil.copytree(d/'reference'/task,Path(tmp)/'subject')
        for f in source(path):
            (path/f).unlink()
        for f,data in source(work).items():
            (path/f).parent.mkdir(exist_ok=True,parents=True)
            (path/f).write_bytes(data)
        future=suite(path)
        shutil.copyfile(here/'probe.go',path/'zz_holdout_test.go')
        p=sp.run(['go','test','-run','^TestHistoricalProbe$','-count=1','-v','.'],
                 env=dict(env,HOLD_TASK=task,HOLD_QUERIES=json.dumps(queries[task])),
                 cwd=path,text=True,errors='replace',capture_output=True,timeout=75)
        values=[json.loads(line.split(' ',2)[2]) for line in p.stdout.splitlines() if line.startswith('RESULT ')]
        if p.returncode or len(values)!=len(queries[task]):
            raise RuntimeError((p.stderr+p.stdout)[-700:])
        return dict(future=future,values=values)

if __name__=='__main__':
    controls={}
    for task in queries:
        seed=d/task
        green=suite(seed)
        before=judge(task,seed)
        after=judge(task,d/'reference'/task)
        targets=[i for i,(x,y) in enumerate(zip(before['values'],after['values'])) if x!=y]
        print(task,green['exit'],before['future']['exit'],after['future']['exit'],targets,after['values'],flush=True)
        assert green['exit']==0 and before['future']['exit']!=0 and after['future']['exit']==0
        assert targets and '#panic' not in after['values']
        controls[task]=dict(seed=green,before=before,after=after,targets=targets)
    (d/'controls.json').write_text(json.dumps(controls,ensure_ascii=False,indent=2)+'\n')
