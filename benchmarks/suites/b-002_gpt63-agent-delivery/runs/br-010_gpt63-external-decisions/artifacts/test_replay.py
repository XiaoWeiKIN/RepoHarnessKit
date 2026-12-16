"""Exploratory replay. No results or examples are shown to the agents."""
from grade import *
from cases import source
def check(job):
    ident,t,v,arm=job
    if not (out/(ident+'.json')).is_file():return
    report=d/'replays'/(ident+'.json')
    if report.exists():return
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        path=shutil.copytree(d/'seed',Path(tmp)/'work')
        pkg=path/'internal/report'
        pkg.mkdir()
        for f in (d/ident/'work/internal/report').glob('*_test.go'):
            shutil.copyfile(f,pkg/f.name)
        rows=[]
        for k in [-1,0,1,2]:
            choice=[1-v if j==k else v for j in range(3)]
            write(pkg/(t+'.go'),source(t,choice))
            code,stdout=go(path,'-json','./internal/report')
            failed=[]
            for line in stdout.splitlines():
                if not line.startswith('{'):continue
                e=json.loads(line)
                if e.get('Test') and e['Action']=='fail':failed.append(e['Test'])
            status='green' if code==0 else 'red' if failed else 'unverified'
            rows.append(dict(flipped=k+1,status=status,failed=failed[:6],digest=hashlib.sha256(stdout.encode()).hexdigest()))
        report.write_text(json.dumps(dict(id=ident,results=rows,valid=rows[0]['status']=='green',detected=[x['flipped'] for x in rows[1:] if x['status']=='red' and rows[0]['status']=='green']),indent=2)+'\n')
if __name__=='__main__':
    (d/'replays').mkdir(exist_ok=True)
    jobs=json.loads((d/'jobs.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(check,jobs))
