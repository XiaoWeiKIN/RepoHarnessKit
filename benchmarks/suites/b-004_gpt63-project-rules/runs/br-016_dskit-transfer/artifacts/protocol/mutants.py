from cases import *
from probes import rules,render
import tempfile,shutil
root=Path.cwd()
env=dict(os.environ,GOPROXY='off',GOTOOLCHAIN='local',GOCACHE=str(root/'cache'),GOWORK='off')
faults={'shard':('return math.MaxInt','return 1'),'cause':('return context.Cause(b.ctx)','return b.ctx.Err()'),'errors':('return es\n}', 'return es[:1]\n}'),'merge':('return results, nil','if len(results)==0{return nil,nil};return results,nil'),'csv':('if len(s) == 0 {','if len(s) == 0 {*v=nil;'),'limits':('clear(m.data)','m.data=make(map[string]T)')}
out={}
for t,(_,pkg,filename,_,_) in cases.items():
    with tempfile.TemporaryDirectory(dir=root/'tmp') as tmp:
        p=shutil.copytree(root/'seeds'/t,Path(tmp)/'seed')
        ref=(root/'refs'/t/filename).read_text()
        a,b=faults[t];assert a in ref
        (p/pkg/filename).write_text(ref.replace(a,b,1))
        (p/pkg/'contract_example_test.go').write_text(render(t,True))
        (p/pkg/'heldout_test.go').write_text(render(t,only=rules[t][0][0]))
        r=sp.run(['go','test','-count=1','-run','^TestRhk','./'+pkg],cwd=p,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
        assert r.returncode and r.stdout.count('--- FAIL: TestRhk')==2,(t,r.stdout)
        out[t]=r.stdout
save(root/'mutants.json',out)
