from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib,json,os,shutil,signal,subprocess as sp,sys,time
from tasks import tasks,prompt

model='gpt-6.3-astra'
d=Path(sys.argv[1]).resolve()
cli=Path(sys.argv[2]).resolve()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def cmd(path,*args):
    return sp.check_output(args,cwd=path,text=True).strip()
def save(p,data):
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def run(job):
    ident,t,v,arm=job
    trial=d/ident
    trial.mkdir()
    work=shutil.copytree(d/'inputs'/t,trial/'work')
    text=''
    if arm!='A':
        variant=('original' if arm=='B' else 'compact')
        for name,h in corpus['index'][variant+'/'+t].items():
            data=corpus['content'][h]
            assert hashlib.sha256(data.encode()).hexdigest()==h
            if name=='SKILL.md':text=data
            else:
                f=work/'guide'/name
                f.parent.mkdir(parents=True,exist_ok=True)
                f.write_text(data)
    request=prompt(t,arm,text,control[t]['text'])
    setup=0
    cmd(work,'git','init','-q')
    cmd(work,'git','add','.')
    cmd(work,'git','-c','user.name=Benchmark','-c','user.email=trial@example.invalid','commit','-qm','seed')
    tree=cmd(work,'git','rev-parse','HEAD^{tree}')
    tmp=trial/'tmp'
    tmp.mkdir()
    home=trial/'home'
    ch=home/'.codex'
    ch.mkdir(parents=True)
    (ch/'config.toml').write_text(f'[projects."{work}"]\ntrust_level = "trusted"\n')
    env=dict(HOME=str(home),CODEX_HOME=str(ch),PATH=os.environ['PATH'],LANG='en_US.UTF-8',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(tmp)+'/')
    args=[str(cli),'exec','-s','read-only','-m',model,'-c','model_reasoning_effort="medium"','-c','approval_policy="never"','--json',request]
    print('START',ident,t,v,arm,time.strftime('%T'),flush=True)
    auth=ch/'auth.json'
    auth.symlink_to(Path.home()/'.codex/auth.json')
    try:
        with (trial/'events').open('wb') as out,(trial/'stderr').open('wb') as err:
            start=time.monotonic()
            proc=sp.Popen(args,cwd=work,env=env,stdin=sp.DEVNULL,stdout=out,stderr=err,start_new_session=True)
            try:
                code=proc.wait(480-setup)
            except sp.TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
                code='timeout'
            elapsed=round(time.monotonic()-start+setup,3)
    finally:
        auth.unlink(missing_ok=True)
    usage=None
    commands=0
    for line in (trial/'events').read_text().splitlines():
        if not line.endswith('}'): continue
        e=json.loads(line)
        if e['type']=='turn.completed': usage=e['usage']
        if e['type']=='item.completed' and e['item']['type']=='command_execution':commands+=1
    models=set()
    for log in ch.glob('sessions/**/*.jsonl'):
        for line in log.read_text().splitlines():
            if not line.endswith('}'): continue
            e=json.loads(line)
            if e['type']=='token_usage_record':models.add(e['payload']['model'])
    row=dict(id=ident,task=t,version=v,arm=arm,tree=tree,code=code,setup_s=setup,elapsed=elapsed,commands=commands,models=sorted(models),usage=usage,events_sha256=digest(trial/'events'),stderr_sha256=digest(trial/'stderr'))
    save(trial/'raw.json',row)
    print('END',ident,code,elapsed,commands,sorted(models),flush=True)
    if code!='timeout' and (code!=0 or models!={model} or not usage): raise RuntimeError(ident)
    shutil.rmtree(tmp)
if __name__=='__main__':
    assert digest(cli)=='3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56'
    corpus=json.loads((d/'guides.json').read_text())
    control=json.loads((d/'controls.json').read_text())
    for row in (d/'checksums').read_text().splitlines():
        sha,name=row.split()
        assert digest(d/name)==sha
    for f,h in json.loads((d/'files.json').read_text()).items():assert digest(d/f)==h
    jobs=[]
    for (t,*_),order in zip(tasks,['ABDC','CDAB','BCAD','DACB','CADB','DBAC','ACBD','BDCA']):
        for arm in order:jobs.append((f'job{len(jobs)+1:02}',t,1,arm))
    save(d/'jobs.json',jobs)
    with ThreadPoolExecutor(max_workers=8) as pool:
        for i in range(0,len(jobs),8):list(pool.map(run,jobs[i:i+8]))
