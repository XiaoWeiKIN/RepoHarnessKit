"""Run only against local snapshots. Output directory must be outside the agents' workspaces."""
from pathlib import Path
import os,sys,subprocess as sp,shutil,json,hashlib,tempfile,concurrent.futures
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from cases import cases,tests,prompt,write
from select_rule import guide
d=Path(sys.argv[1]).resolve()
out=d/'observations'
out.mkdir(exist_ok=True)
diffs=d/'patches'
diffs.mkdir(exist_ok=True)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def git(work,*args):
    return sp.check_output(['git',*args],cwd=work,text=True)
env=dict(HOME=str(d/'judge'),PATH=os.environ['PATH'],GOPROXY='off',GOWORK='off',GOTOOLCHAIN='local',GOCACHE=str(d/'judge-cache'),GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip())
def go(work,*args):
    r=sp.run(['go','test','-count=1',*args],cwd=work,env=env,text=True,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=100)
    return r.returncode,r.stdout.replace(str(d),'<root>')
def views(trial,task,v):
    log,=(trial/'home/.codex').glob('sessions/**/*.jsonl')
    messages=[]
    outputs=[]
    for line in log.read_text().splitlines():
        e=json.loads(line)
        if e['type']!='response_item': continue
        r=e['payload']
        if r['type']=='message' and r.get('role')=='user':
            messages.extend(x.get('text','') for x in r['content'])
        if r['type'] in ('custom_tool_call_output','function_call_output'):
            outputs.append(str(r.get('output','')))
    events=[json.loads(l) for l in (trial/'events').read_text().splitlines() if l.endswith('}')]
    assert any(prompt(task) in m for m in messages)
    records=guide(d/f'ops{v}.json',prompt(task)).strip()
    cmds=[x['item'] for x in events if x['type']=='item.completed' and x['item']['type']=='command_execution']
    assert events[-1]['type']=='turn.completed'
    runs=[x['exit_code'] for x in cmds if 'go test' in x.get('command','')]
    return dict(guide_visible=any(records in s for s in messages),decision_in_output=any(cases[task][7][v] in s for s in outputs),
                docs_command=any('docs' in x['command'] for x in cmds),go_test_exit=runs,
                session_sha256=sha(log),commands_verified=len(cmds),usage_verified=events[-1]['usage'])
def grade(job):
    ident,t,v,arm=job
    trial=d/ident
    dest=out/(ident+'.json')
    if dest.exists() or not (trial/'raw.json').exists():return
    w=trial/'work'
    r=json.loads((trial/'raw.json').read_text())
    assert (r['task'],r['version'],r['arm'])==(t,v,arm) and r['code']==0 and r['models']==['gpt-6.3-astra']
    assert not (trial/'home/.codex/auth.json').is_symlink()
    assert r['events_sha256']==sha(trial/'events')
    assert git(w,'rev-list','--count','HEAD').strip()=='1' and git(w,'rev-parse','HEAD^{tree}').strip()==r['tree']
    assert (w/'AGENTS.md').is_file()==(arm=='H')
    assert (w/'docs/decisions.json').is_file()==(arm!='A')
    if arm!='A':assert sha(w/'docs/decisions.json')==sha(d/f'ops{v}.json')
    r['view']=views(trial,t,v)
    assert r['view'].pop('usage_verified')==r['usage'] and r['view'].pop('commands_verified')==r['commands']
    assert r['view']['guide_visible']==(arm=='H')
    if arm=='A':assert not r['view']['decision_in_output']
    r['code_tree']=git(w,'rev-parse','HEAD:internal').strip()
    changes=set(git(w,'diff','HEAD','--name-only').splitlines()+git(w,'ls-files','--others','--exclude-standard').splitlines())
    r['changes']=sorted(changes)
    r['in_scope']=all(Path(f).parent==Path('internal/report') and f.endswith('.go') for f in changes)
    r['test_changed']=any(f.endswith('_test.go') and (w/f).is_file() for f in changes)
    assert not any(p.is_symlink() for p in (w/'internal/report').rglob('*'))
    patch=git(w,'diff','HEAD','--','internal/report')
    for f in sorted(git(w,'ls-files','--others','--exclude-standard','internal/report').splitlines()):
        patch+=sp.run(['git','diff','--no-index','/dev/null',f],cwd=w,text=True,stdout=sp.PIPE).stdout
    p=diffs/(ident+'.diff')
    p.write_text(patch)
    r['patch_sha256']=sha(p)
    status,stdout=go(w,'./...')
    r['unit']={'exit':status,'log':stdout[:1600]}
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        path=shutil.copytree(d/'seed',Path(tmp)/'work')
        pkg=path/'internal/report'
        pkg.mkdir()
        for f in (w/'internal/report').glob('*.go'):
            if not f.name.endswith('_test.go'):shutil.copyfile(f,pkg/f.name)
        shutil.copyfile(d/'scaffolds'/t/'public_test.go',pkg/'public_test.go')
        write(pkg/'hidden_test.go',tests(t,v))
        code,stdout=go(path,'-json','./internal/report')
    checks={}
    details=[]
    for l in stdout.splitlines():
        if not l.startswith('{'):continue
        e=json.loads(l)
        if e.get('Test') and e['Action'] in ['pass','fail']:checks[e['Test']]=e['Action']
        if 'sample ' in e.get('Output',''):details.append(e['Output'].strip())
    r['hidden']=dict(exit=code,checks=checks,details=details)
    if len(checks)!=5:r['hidden']['error']=stdout[-1000:]
    r['misses']=[i for i in (1,2,3) if checks.get('TestRule'+str(i))!='pass']
    r['guard_fail']=any(checks.get('Test'+key)!='pass' for key in ['Guard','Public'])
    r['strict']=bool(not code and not status and len(checks)==5 and r['in_scope'] and r['test_changed'])
    dest.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print(ident,t,v,arm,r['misses'],r['strict'],flush=True)
if __name__=='__main__':
    (d/'judge').mkdir(exist_ok=True)
    jobs=json.loads((d/'jobs.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(grade,jobs))
