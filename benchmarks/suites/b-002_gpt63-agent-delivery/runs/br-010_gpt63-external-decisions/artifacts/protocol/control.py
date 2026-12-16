from cases import *
import shutil,sys,tempfile,os
d=Path(sys.argv[1]).resolve()
env=dict(os.environ,GOCACHE=str(d/'cache'),GOPROXY='off',GOWORK='off',GOTOOLCHAIN='local')
def probe(path):
    r=sp.run(['go','test','-count=1','-json','./internal/report'],cwd=path,env=env,stdout=sp.PIPE,text=True)
    status={}
    for line in r.stdout.splitlines():
        item=json.loads(line)
        if 'Test' in item and item['Action'] in ('pass','fail'):
            status[item['Test']]=item['Action']
    if not status: print(r.stdout[-1200:])
    return status

if __name__=='__main__':
    results={}
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        p=shutil.copytree(d/'seed',Path(tmp)/'work')
        target=p/'internal/report'
        for t in cases:
            shutil.copytree(d/'scaffolds'/t,target)
            for v in (0,1):
                write(target/'hidden_test.go',tests(t,v))
                write(target/(t+'.go'),source(t,[v]*3))
                row={}
                for bit in (-1,0,1,2,3):
                    if bit>=0:
                        choice=[1-v if k==bit or bit==3 else v for k in range(3)]
                        write(target/(t+'.go'),source(t,choice))
                    s=probe(p)
                    assert len(s)==5,(t,v,bit,s)
                    if bit>=0:
                        assert {k for k,w in s.items() if w=='fail'}==({'TestRule'+str(bit+1)} if bit<3 else {'TestRule1','TestRule2','TestRule3'}),(t,v,bit,s)
                    else:
                        assert set(s.values())=={'pass'},(t,v,s)
                    row[str(bit)]=s
                results[t+str(v)]=row
                print(t,v,'pass',flush=True)
            shutil.rmtree(target)
    (d/'controls.json').write_text(json.dumps(results,indent=2)+'\n')
