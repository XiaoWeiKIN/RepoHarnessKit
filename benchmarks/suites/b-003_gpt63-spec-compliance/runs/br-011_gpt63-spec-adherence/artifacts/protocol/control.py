from cases import *
from probes import render
from rules import active
import tempfile,os,shutil
d=Path(sys.argv[1]).resolve()
env=dict(os.environ,GOWORK='off',GOPROXY='off',GOCACHE=str(d/'cache'))
rows={}
for t,g in groups.items():
    if g=='report':continue
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        p=shutil.copytree(d/'seeds'/t,Path(tmp)/'work')
        (p/'probe_test.go').write_text(render(t,''))
        code=render(t,'ref')
        if g=='boundary':
            impl=p/'entry.go'
            header=impl.read_text().split('// '+('Ingest' if t=='ingest' else 'Reserve'))[0]
            code=header.replace('import (',code.split('func ')[0]+'\nimport (')+'func '+code.split('func ',1)[1]
            wrong=code.replace('return err}', 'return ErrInput}')
        else:
            impl=p/'client.go'
            wrong=code.replace('return c.fn(ctx,id)','v,_:=c.fn(ctx,id);return v,nil')
        for variant,body in [('ok',code),('bad',wrong)]:
            impl.write_text(body)
            run=sp.run(['go','test','-vet=all','-count=1','-json','.'],cwd=p,env=env,text=True,stdout=sp.PIPE,stderr=sp.STDOUT)
            status={}
            for line in run.stdout.splitlines():
                if not line.startswith('{'):continue
                r=json.loads(line)
                if r.get('Test') and r['Action'] in ['pass','fail']:status[r['Test']]=r['Action']
            probes={'Test'+q['probe'] for q in active(t).values() if q['probe'][0].isupper()}
            if g=='option':probes.add('TestApply')
            assert set(status)==probes and {k for k,v in status.items() if v=='fail'}==({'TestError'} if variant=='bad' else set()),(t,variant,run.stdout[-900:],probes,status)
            rows[t+'-'+variant]=status
            print(t,variant,len(status),flush=True)
(d/'controls.json').write_text(json.dumps(rows,indent=2)+'\n')
