from pathlib import Path
import sys,json,shutil,tempfile,subprocess as sp
from broker import verify
from diagnose import analyze,execute,here
from portable import discover
from effect import feedback
root=Path(sys.argv[1]).resolve()
index={}
for t,q in json.loads((here/'tasks.json').read_text()).items():
    before=root/t
    fixed=root/'reference'/t
    spec=json.loads((here/'symptoms.json').read_text())[t]
    plan=analyze(root,before,q,spec)
    base=discover(before,q)
    _,obs=execute(root,before,spec,False)
    assert all(all(e[k]==r[k] for k in ('pass','value','error')) for e,r in zip(plan['examples'],obs))
    assert [e['pass'] for e in obs]==[False,True,False,True]
    orig=verify(root,before,before,plan)
    assert orig['ok']
    repaired=feedback(root,before,fixed,plan,verify(root,before,fixed,plan))
    print(t,[x['pass'] for x in repaired['probe']],repaired['effect']['status'],flush=True)
    assert repaired['ok']
    index[t]=dict(portable=base,enhanced=plan,seed=orig,positive_control=repaired)
(root/'transfer.json').write_text(json.dumps(index,indent=2,ensure_ascii=False)+'\n')
