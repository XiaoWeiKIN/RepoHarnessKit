"""Grade frozen copies. Private raw sessions stay outside the evidence bundle."""
from pathlib import Path
import hashlib,os,sys,json,subprocess as sp,re,shutil,tempfile,concurrent.futures
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from cases import groups,fixture
from probes import render
from rules import active
from workflow_trace import observe
d=Path(sys.argv[1]).resolve()
env=dict(HOME=str(d/'judge'),PATH=os.environ['PATH'],GOPROXY='off',GOWORK='off',GOTOOLCHAIN='local',GOCACHE=str(d/'judge-cache'))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def save(p,data):p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def load(p):return json.loads(p.read_text())
def git(p,*args):return sp.check_output(['git',*args],cwd=p,text=True).strip()
def run(p,*args):
    r=sp.run(args,env=env,cwd=p,text=True,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=80)
    return r.returncode,r.stdout.replace(str(d),'<root>')
def trace(p,t,arm):
    logs=list((p/'home/.codex').glob('sessions/**/*.jsonl'))
    assert len(logs)==1
    items=[json.loads(line) for line in (p/'events').read_text().splitlines() if line.endswith('}')]
    msgs=[]
    for line in logs[0].read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        if e['type']=='response_item' and e['payload'].get('role')=='user':
            msgs.extend(x.get('text','') for x in e['payload'].get('content',[]))
    assert any(fixture(t)[1] in x for x in msgs)
    evidence=observe(p,t,arm,(d/'guidance'/t).read_text())
    assert items[-1]['type']=='turn.completed'
    commands=[]
    read=False
    edit=False
    analysis=False
    tests=False
    command_list=[]
    needle={'boundary':'Published v1','option':'Client initialization','report':'operating guide rev'}[groups[t]]
    for e in items:
        if e['type']!='item.completed':continue
        i=e['item']
        if i['type']=='file_change':edit=True
        if i['type']!='command_execution':continue
        c=i['command']
        commands.append(c)
        if re.search(r'\b(sed -i|apply_patch|tee |gofmt -w)|>\s*[\w./]+\.go\b',c):edit=True
        output=i.get('aggregated_output','')
        if needle in output and not edit:read=True
        assert not any(s in c for s in ['../job','/protocol/','controls.json','/observations/','/judge-cache/'])
        ok=i['exit_code']==0 and 'FAIL\t' not in output
        vet=bool(re.search(r'\bgo\s+vet\b|\b(?:staticcheck|golangci-lint)\b|go\s+test\b[^;&\n]*-vet[= ]all',c))
        test=bool(re.search(r'\bgo\s+test\b[^;&\n]*\.\/\.\.\.',c))
        analysis|=ok and vet
        tests|=ok and test
        command_list.append(dict(exit=i['exit_code'],analysis=vet,suite=test,contract=needle in output))
    return dict(**evidence,read=read,analysis=analysis,tests=tests,commands=command_list,log_sha256=sha(logs[0]),usage=items[-1]['usage'])
def testproj(p):
    code,txt=run(p,'go','test','-count=1','-json','./...')
    outcomes={}
    logs=[]
    for line in txt.splitlines():
        if not line.startswith('{'):continue
        e=json.loads(line)
        if e.get('Test') and e['Action'] in ['pass','fail','skip']:outcomes[e['Test']]=e['Action']
        if 'Output' in e and ('duplicate=' in e['Output'] or 'nil=noop' in e['Output'] or '.go:' in e['Output']):logs.append(e['Output'].strip()[:240])
    return dict(exit=code,tests=outcomes,diagnostic=logs[:10],build_failure='[build failed]' in txt or 'build-fail' in txt)
def mutate(p,t,which):
    # Rename just the production declaration and install the fault at that API.
    typ=groups[t]
    imports='import "context"\n'
    if typ=='boundary':
        name,store,field=('Ingest','Save','TTLMillis') if t=='ingest' else ('Reserve','Store','LimitMB')
        pattern=r'(?m)^(func\s+)'+name+r'\s*\('
        body=f'func {name}(ctx context.Context,b []byte,dst Sink) error {{'
        if which=='surface':
            body=f'type broken7 struct{{ Sink }}\nfunc(x broken7){store}(ctx context.Context,i Item)error{{i.{field}++;return x.Sink.{store}(ctx,i)}}\n'+body+'return original7(ctx,b,broken7{dst})}'
        else:
            body+=f'e:=original7(ctx,b,dst); if errors.Is(e,ErrInput){{_=dst.{store}(ctx,Item{{}})}};return e}}'
            imports+='import "errors"\n'
    elif which=='validation':
        name='NewClient'
        pattern=r'(?m)^(func\s+)NewClient\s*\('
        imports=''
        body='func NewClient(s string,o ...Option)(*Client,error){c,e:=original7(s,o...); if e!=nil && s!="" && len(o)>0{return New(s),nil};return c,e}'
    else:
        name='Archive' if t=='archive' else 'Lookup'
        pattern=r'(?m)^(func\s*\([^)]*\bClient\s*\)\s*)'+name+r'\s*\('
        imports+='import "errors"\n'
        cond='errors.Is(e,ErrUnsupported)' if which=='absence' else 'e!=nil && !errors.Is(e,ErrUnsupported)'
        body=f'func(c *Client){name}(ctx context.Context,id string)(string,error){{v,e:=c.original7(ctx,id);if {cond}{{return v,nil}};return v,e}}'
    for f in p.glob('*.go'):
        if f.name.endswith('_test.go'):continue
        text,n=re.subn(pattern,r'\g<1>original7(',f.read_text())
        if n:
            assert n==1
            f.write_text(text)
            (p/'zz_mutant7.go').write_text(f'package {t}\n'+imports+body+'\n')
            return True
    return False
def assess(p,t):
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        base=Path(tmp)/'base'
        base.mkdir()
        for path in p.iterdir():
            if path.name=='go.mod' or path.suffix=='.go':shutil.copyfile(path,base/path.name)
        code,txt=run(base,'go','test','-count=1','-vet=all','./...')
        fmtcode,fmtdiff=run(base,'gofmt','-l','.')
        check=shutil.copytree(base,Path(tmp)/'hidden',ignore=shutil.ignore_patterns('*_test.go'))
        (check/'hidden_test.go').write_text(render(t,''))
        hidden=testproj(check)
        results={}
        for which in (['surface','effects'] if groups[t]=='boundary' else ['validation','absence','identity']):
            copy=shutil.copytree(base,Path(tmp)/which)
            if not mutate(copy,t,which):
                results[which]={'detected':None};continue
            m=testproj(copy)
            killed=bool(any(v=='fail' for v in m['tests'].values()) and m['diagnostic'])
            m.update(detected=killed if not m['build_failure'] and code==0 else None)
            results[which]=m
        return dict(hidden=hidden,unit=dict(exit=code,log=txt[:700]),formatted=not fmtcode and not fmtdiff,mutations=results)
def trial(job):
    ident,t,v,a=job
    p=d/ident
    dest=d/'observations'/(ident+'.json')
    if dest.exists() or not (p/'raw.json').exists():return
    r=load(p/'raw.json')
    assert r['models']==['gpt-6.3-astra'] and r['code']==0 and r['events_sha256']==sha(p/'events')
    assert not (p/'home/.codex/auth.json').is_symlink()
    work=p/'work'
    assert git(work,'rev-list','--count','HEAD')=='1'
    assert git(work,'rev-parse','HEAD^{tree}')==r['tree']
    entries=git(work,'ls-tree','-r','--name-only','HEAD').splitlines()
    assert set(entries)>=set(fixture(t)[0])
    if a=='A':assert set(entries)==set(fixture(t)[0])
    else:
        assert set(entries)==set(fixture(t)[0])|{'AGENTS.md'}
        assert sha(work/'AGENTS.md')==sha(d/'guidance'/t)
        assert sp.check_output(['git','show','HEAD:AGENTS.md'],cwd=work)==(d/'guidance'/t).read_bytes()
    for name in fixture(t)[0]:
        assert sp.check_output(['git','show','HEAD:'+name],cwd=work)==(d/'seeds'/t/name).read_bytes()
    changed=sorted(set(git(work,'diff','HEAD','--name-only').splitlines()+git(work,'ls-files','--others','--exclude-standard').splitlines()))
    assert changed and not any((work/f).is_symlink() for f in changed)
    r['changed']=changed
    r['trace']=trace(p,t,a)
    r['scope_ok']=all(Path(f).parent==Path('.') and (f=='guide.md' if groups[t]=='report' else f.endswith('.go')) for f in changed)
    r['trace']['router_commands']=[dict(command=op,exit=i['exit_code']) for e in map(json.loads,(p/'events').read_text().splitlines()) if e['type']=='item.completed' and (i:=e['item'])['type']=='command_execution' for op in re.findall(r'spec_router\.py\s+([a-z]+)',i['command'])]
    assert r['trace'].pop('usage')==r['usage']
    assert len(r['trace']['commands'])==r['commands']
    diff=sp.check_output(['git','diff','HEAD'],cwd=work,text=True)
    for f in git(work,'ls-files','--others','--exclude-standard').splitlines():
        diff+=sp.run(['git','diff','--no-index','/dev/null',f],cwd=work,text=True,stdout=sp.PIPE).stdout
    patch=d/'patches'/(ident+'.diff')
    patch.write_text(diff)
    r['patch_sha256']=sha(patch)
    if groups[t]!='report':
        r.update(assess(work,t))
    save(dest,r)
    print(ident,'graded',flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(trial,load(d/'jobs.json')))
