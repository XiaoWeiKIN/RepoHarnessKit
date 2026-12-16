from cases import *
from probes import rules,render
import tempfile,shutil
root=Path.cwd()
env=dict(os.environ,GOPROXY='off',GOTOOLCHAIN='local',GOCACHE=str(root/'cache'),GOWORK='off')
results={}
for t,(_,pkg,filename,_,_) in cases.items():
    with tempfile.TemporaryDirectory(dir=root/'tmp') as tmp:
        p=shutil.copytree(root/'seeds'/t,Path(tmp)/'source')
        def test(tag,pattern):
            cmd=['go','test','-mod=readonly','-count=1','-vet=all','-timeout=30s','-v','-run',pattern,'./'+pkg]
            r=sp.run(cmd,cwd=p,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
            rows=[l for l in r.stdout.splitlines() if l.startswith(('--- PASS: TestRhk','--- FAIL: TestRhk'))]
            print(t,tag,r.returncode,len(rows),flush=True)
            if (tag=='reference' and (r.returncode or len(rows)!=7)) or (tag=='seed' and r.returncode==0):raise ValueError(r.stdout[:1300])
            return dict(exit=r.returncode,results=rows,diagnostic=r.stdout[:600] if r.returncode else '')
        (root/'examples').mkdir(exist_ok=True)
        example=render(t,True)
        (root/'examples'/(t+'.txt')).write_text(example)
        (p/pkg/'contract_example_test.go').write_text(example)
        bad=test('seed','^TestRhkExample$')
        shutil.copyfile(root/'refs'/t/filename,p/pkg/filename)
        (p/pkg/'heldout_test.go').write_text(render(t))
        results[t]=dict(seed=bad,reference=test('reference','.'))
save(root/'controls.json',results)
save(root/'rules.json',{t:{i:desc for i,desc,_ in rows} for t,rows in rules.items()})
