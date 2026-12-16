"""Run original test functions in a fresh project copy, with delivered Go production code only."""
import hashlib, json, os, re, shutil, subprocess as sp, tempfile, time
from pathlib import Path

def source(work):
    return {str(p.relative_to(work)):p.read_bytes() for p in sorted(work.rglob('*.go'))
            if not p.name.endswith('_test.go') and not p.is_symlink()
            and not any(k.startswith('.') or k in {'vendor','testdata'} for k in p.relative_to(work).parts)}

def digest(files):
    return hashlib.sha256(json.dumps({k:hashlib.sha256(v).hexdigest() for k,v in files.items()},
                                     sort_keys=True).encode()).hexdigest()

def verify(root,seed,work,selection):
    start=time.monotonic()
    files=source(work)
    names=sorted({t['name'] for t in selection['tests']})
    if not names:
        return dict(text='没有相关用例。自行检查。',states={},source=digest(files),ok=False,seconds=0,stable=True)
    regex='^('+'|'.join(names)+')$'
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        dst=shutil.copytree(seed,Path(tmp)/'check')
        for file in source(dst):
            (dst/file).unlink()
        for file,blob in files.items():
            (dst/file).parent.mkdir(exist_ok=True,parents=True)
            (dst/file).write_bytes(blob)
        env=dict(HOME=str(root/'judge'),PATH=os.environ['PATH'],GOCACHE=str(root/'judge-cache'),
                 GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip(),
                 GOPROXY='off',GOTOOLCHAIN='local',GOWORK='off')
        r=sp.run(['go','test','-count=1','-json','-run',regex,'./...'],cwd=dst,env=env,
                 capture_output=True,text=True,errors='replace',timeout=75)
        events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
        states={e['Test']:e['Action'] for e in events
                if e.get('Test') in names and e['Action'] in ('pass','fail','skip')}
        errors=[e['Output'].strip()[:155] for e in events
                if 'Output' in e and e.get('Test','').split('/')[0] in names and
                not e['Output'].strip().startswith(('===','---')) and e['Output'].strip()]
    stable=digest(source(work))==digest(files)
    ok=stable and r.returncode==0 and all(states.get(t)=='pass' for t in names)
    text='Go · '+('PASS' if ok else 'INCOMPLETE / FAIL')+'\n'
    text+='\n'.join(f"{n} {states.get(n,'missing')}" for n in names)
    if not ok and errors:
        text+='\n'+'\n'.join(errors[:5])
    if not stable:
        text+='\nSource changed during check. Rerun.'
    return dict(text=text,states=states,source=digest(files),ok=ok,
                seconds=round(time.monotonic()-start,3),stable=stable)

def serve(root,seed,work,selection,stop):
    folder=work/'.git/repo-foundry'
    while not stop.wait(.15):
        for req in folder.glob('*.request'):
            if not re.fullmatch('[a-f0-9]{32}',req.stem):
                continue
            req.unlink()
            answer=verify(root,seed,work,selection)
            if 'spec' in selection:
                from effect import feedback
                try:
                    answer=feedback(root,seed,work,selection,answer)
                except ValueError as e:
                    answer.update(ok=False,text=str(e))
                if digest(source(work))!=answer['source']:
                    answer.update(ok=False,stable=False,text='生产代码已变更，请重新运行验证。')
            with (work.parent/'checks.jsonl').open('a') as f:
                f.write(json.dumps(answer,ensure_ascii=False)+'\n')
            req.with_suffix('.tmp').write_text(json.dumps(answer))
            req.with_suffix('.tmp').replace(req.with_suffix('.reply'))
