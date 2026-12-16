"""Score sanitized CLI records and replay all production patches independently."""
from pathlib import Path
import os,sys,hashlib,json,re,tempfile,subprocess as sp,shutil,concurrent.futures
root=Path.cwd()
sys.path.insert(0,str(root/'protocol'))
from cases import cases,save,prompt
from probes import render,rules
env=dict(PATH=os.environ['PATH'],HOME=str(root/'judge'),GOCACHE=str(root/'judge-cache'),GOPROXY='off',GOWORK='off',GOTOOLCHAIN='local',GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True,env=dict(os.environ,GOTOOLCHAIN='local')).strip())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(p,*args):return sp.check_output(args,cwd=p)
def inspect(p,r):
    logs,=(p/'home/.codex').glob('sessions/**/*.jsonl')
    usage=[];texts=[]
    for l in logs.read_text().splitlines():
        if not l.endswith('}'): continue
        e=json.loads(l);v=e['payload']
        if e['type']=='token_usage_record':
            u=v['usage']
            usage.append([u[k] for k in ('input_tokens','cached_input_tokens','output_tokens')])
        if e['type']=='response_item' and v.get('role') in ('developer','user'):
            texts.extend(x['text'] for x in v.get('content',[]) if 'text' in x)
    assert any(prompt(r['task']) in x for x in texts)
    assert [sum(x) for x in zip(*usage)]==[r['usage'][k] for k in ('input_tokens','cached_input_tokens','output_tokens')]
    seen=[f for f in ['lite','project'] if any((root/(f+'.txt')).read_text().strip() in x for x in texts)]
    commands=[]
    for l in (p/'events').read_text().splitlines():
        e=json.loads(l);i=e.get('item',{})
        if e['type']!='item.completed' or i.get('type')!='command_execution':continue
        c=i['command'];o=i['aggregated_output']
        commands.append(dict(exit=i['exit_code'],router='spec_router.py' in c,vet=bool(re.search(r'\bgo\s+vet\b|\bgo\s+test\b[^;&\n]*-vet[= ]all',c)),test=bool(re.search(r'\bgo\s+test\b[^;&\n]*\.\/\.\.',c)),go_ok=bool(re.search(r'(?m)^ok\s+github.com/grafana/dskit/',o)),example_in_output='TestRhkExample' in o,bytes=len(o.encode())))
    assert len(commands)==r['commands'] and e['type']=='turn.completed'
    return dict(usage=usage,visible=seen,commands=commands,log_sha256=sha(logs))
def test(p,pattern):
    cmd=['go','test','-json','-mod=readonly','-vet=all','-count=1','-timeout=30s','./...'] if not pattern else ['go','test','-json','-mod=readonly','-vet=off','-count=1','-timeout=30s','-run','^TestRhk','./'+pattern]
    r=sp.run(cmd,cwd=p,env=env,text=True,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=90)
    statuses={};fail=[]
    for line in r.stdout.splitlines():
        if not line.startswith('{'):fail.append(line);continue
        e=json.loads(line)
        name=e.get('Test','')
        if e.get('Action') in ('pass','fail','skip') and name and '/' not in name:statuses[name]=e['Action']
        if e.get('Action') in ['build-output','output'] and 'PASS' not in e.get('Output','') and 'RUN' not in e.get('Output',''):fail.append(e.get('Output',''))
    diag=''.join(fail).replace(str(root),'<dir>')
    return dict(exit=r.returncode,status=statuses,diagnostic=diag[-1100:] if r.returncode else '')
def replay(task,arm,changed,w):
    pkg=cases[task][1]
    with tempfile.TemporaryDirectory(dir=root/'tmp') as temp:
        base=shutil.copytree(root/'seeds'/task,Path(temp)/'base')
        for f in changed:
            if f.endswith('.go') and not f.endswith('_test.go') and Path(f).parent==Path(pkg):
                if (w/f).exists():shutil.copyfile(w/f,base/f)
                else:(base/f).unlink()
        submitted=shutil.copytree(base,Path(temp)/'submitted')
        if arm=='D':shutil.copyfile(root/'examples'/(task+'.txt'),submitted/pkg/'contract_example_test.go')
        newtests=[]
        for f in changed:
            if f.endswith('_test.go') and Path(f).parent==Path(pkg) and (w/f).exists() and not (submitted/f).exists():
                shutil.copyfile(w/f,submitted/f)
                newtests.append(f)
        suite=test(submitted,None)
        fmt=check(submitted,'gofmt','-l',pkg).decode().splitlines()
        hidden=base/pkg/'rhk_hidden_test.go'
        hidden.write_text(render(task))
        full=test(base,pkg)
        results={};isolated={}
        for k,desc,body in rules[task]:
            name='TestRhk'+k
            if name in full['status']:res=full
            else:
                hidden.write_text(render(task,only=k));res=isolated[k]=test(base,pkg)
            results[k]=res['status'].get(name)=='pass'
        return dict(suite=suite,gofmt=[n for n in fmt if n in changed],added_tests=newtests,hidden=full,isolated=isolated,scores=results)
def grade(job):
    ident,t,_,a=job
    dest=root/'observations'/(ident+'.json')
    p=root/ident;w=p/'work'
    if dest.exists() or not (p/'raw.json').exists():return
    r=json.loads((p/'raw.json').read_text())
    assert r['code']==0 and r['models']==['gpt-6.3-astra'] and r['events_sha256']==sha(p/'events') and r['stderr_sha256']==sha(p/'stderr')
    assert not (p/'home/.codex/auth.json').is_symlink()
    git=lambda *args:check(w,'git',*args).decode().strip()
    assert git('rev-parse','HEAD^{tree}')==r['tree'] and git('rev-list','--count','HEAD')=='1'
    files={str(f.relative_to(root/'seeds'/t)):f for f in (root/'seeds'/t).rglob('*') if f.is_file()}
    if a!='A':files['AGENTS.md']=root/('lite.txt' if a=='B' else 'project.txt')
    if a=='D':files[cases[t][1]+'/contract_example_test.go']=root/'examples'/(t+'.txt')
    assert set(git('ls-tree','-r','--name-only','HEAD').splitlines())==set(files)
    assert all(check(w,'git','show','HEAD:'+n)==f.read_bytes() for n,f in files.items())
    changed=sorted(set(git('diff','HEAD','--name-only').splitlines()+git('ls-files','--others','--exclude-standard').splitlines()))
    assert not any((w/f).is_symlink() for f in changed)
    scope=all(Path(f).parent==Path(cases[t][1]) and f.endswith('.go') and not (f in files and f.endswith('_test.go')) for f in changed)
    diff=check(w,'git','diff','HEAD','--','*.go')
    for f in git('ls-files','--others','--exclude-standard').splitlines():
        if f.endswith('.go'):diff+=sp.run(['git','diff','--no-index','/dev/null',f],cwd=w,stdout=sp.PIPE).stdout
    patch=root/'patches'/(ident+'.diff');patch.write_bytes(diff)
    r.update(scope_ok=scope,changed=changed,patch_sha256=sha(patch),trace=inspect(p,r),**replay(t,a,changed,w))
    save(dest,r)
    print(ident,t,a,r['trace']['visible'],r['scope_ok'],r['suite']['exit'],[k for k,v in r['scores'].items() if not v],flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(grade,json.loads((root/'jobs.json').read_text())))
