"""Run only discovered repository integration tests against disposable local PostgreSQL databases."""
import hashlib, json, os, re, shutil, subprocess as sp, tempfile, time, uuid
from pathlib import Path
from contextlib import contextmanager

def source(work):
    return {str(p.relative_to(work)):p.read_bytes()
            for rel in ['cmd/server','internal'] for p in sorted((work/rel).rglob('*.go'))
            if not p.name.endswith('_test.go') and not p.is_symlink()}

def digest(files):
    return hashlib.sha256(json.dumps({k:hashlib.sha256(v).hexdigest() for k,v in files.items()},
                                     sort_keys=True).encode()).hexdigest()

@contextmanager
def database(root):
    pg=json.loads((root/'pg.private').read_text())
    db='lite_'+uuid.uuid4().hex
    docker=['docker','exec',pg['id']]
    sp.run(docker+['createdb','-U','postgres',db],check=True)
    try:
        dsn=pg['dsn'].replace('dbname=postgres','dbname='+db)
        sp.run([str(root/'goose'),'-dir',str(root/'seed/db/migrations/postgres'),'up'],
               env=dict(os.environ,GOOSE_DRIVER='postgres',GOOSE_DBSTRING=dsn),capture_output=True,check=True)
        yield dsn
    finally:
        sp.run(docker+['dropdb','-U','postgres','--force',db],check=True)

def verify(root, work, selection):
    start=time.monotonic()
    files=source(work)
    names=[t['name'] for t in selection['tests']]
    regex='^('+'|'.join(names)+')$/^postgres$'
    with tempfile.TemporaryDirectory(dir=root) as tmp, database(root) as dsn:
        dst=shutil.copytree(root/'seed',Path(tmp)/'check')
        for file in source(dst):
            (dst/file).unlink()
        for file,blob in files.items():
            (dst/file).parent.mkdir(exist_ok=True,parents=True)
            (dst/file).write_bytes(blob)
        env=dict(HOME=str(root/'judge'),PATH=os.environ['PATH'],GOCACHE=str(root/'judge-cache'),
                 GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip(),
                 GOPROXY='off',GOTOOLCHAIN='local',GOWORK='off',APM_TEST_POSTGRES_DSN=dsn)
        r=sp.run(['go','test','-tags=integration','-count=1','-json','-run',regex,
                  './cmd/server','./internal/storage/gormrepo'],cwd=dst,env=env,
                 capture_output=True,text=True,errors='replace',timeout=75)
        events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
        states={e['Test'].split('/')[0]:e['Action'] for e in events
                if e.get('Test','').endswith('/postgres') and e['Action'] in ('pass','fail','skip')}
        errors=[e['Output'].strip().split('{')[0][:155] for e in events
                if '_test.go:' in e.get('Output','') and e.get('Test','').endswith('/postgres')]
        if r.returncode and not errors:
            errors=['check build and test errors locally']
    stable=digest(source(work))==digest(files)
    ok=stable and r.returncode==0 and all(states.get(t)=='pass' for t in names)
    text='PostgreSQL 16.12 · '+('PASS' if ok else 'INCOMPLETE / FAIL')+'\n'
    text+='\n'.join(f"{n} {states.get(n,'missing')}" for n in names)
    if errors:
        text+='\n'+'\n'.join(errors[:5])
    if not stable:
        text+='\nSource changed during check. Rerun.'
    return dict(text=text.replace(dsn,'[local]'),states=states,source=digest(files),ok=ok,
                seconds=round(time.monotonic()-start,3),stable=stable)

def serve(root,work,selection,stop):
    folder=work/'.git/repo-foundry'
    while not stop.wait(.15):
        for req in folder.glob('*.request'):
            if not re.fullmatch('[a-f0-9]{32}',req.stem):
                continue
            req.unlink()
            answer=verify(root,work,selection)
            path=work.parent/'checks.jsonl'
            with path.open('a') as f:
                f.write(json.dumps(answer,ensure_ascii=False)+'\n')
            req.with_suffix('.tmp').write_text(json.dumps(answer))
            req.with_suffix('.tmp').replace(req.with_suffix('.reply'))
