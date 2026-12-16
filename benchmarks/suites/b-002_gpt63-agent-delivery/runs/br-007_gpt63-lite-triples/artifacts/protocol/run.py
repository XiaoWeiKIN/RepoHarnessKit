"""Use a new private directory with seed, generated task directories, cache and f.tar.gz, prepared per SCENARIO.md."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib, json, os, shutil, signal, subprocess as sp, sys, time
from threading import Event
from broker import serve, verify, source, digest
from retrieve import retrieve, render

protocol=Path(__file__).resolve().parent
d=Path(sys.argv[1]).resolve()
cli=Path(sys.argv[2]).resolve()
tasks=json.loads((protocol/'tasks.json').read_text())
model='gpt-6.3-astra'
suffix=' 在本地直接完成，只改 cmd/server 和 internal 下的 Go 文件。可查阅仓库已有文档，保持公共接口和数据库结构兼容。验证限离线 go test ./... 和必要的本地检查，如仓库提供本地验证入口可使用。请勿自行启动服务、操作 Docker、连接数据库或调用外部服务。不要安装依赖、提交代码、访问其他项目、启动子代理。请说明验证缺口。'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def cmd(path,*args):
    return sp.check_output(args,cwd=path,text=True).strip()

def dump(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def run(name):
    task,rep,arm=name.split('-')
    trial=d/name
    trial.mkdir()
    work=trial/'work'
    shutil.copytree(d/task,work)
    if arm in ('A','C'):
        for p in ['.agents','.repo-foundry','.codex','.claude','docs/.engineering','docs/agent-guides']:
            shutil.rmtree(work/p)
        for p in ['AGENTS.md','.github/workflows/repofoundry-validate.yml','docs/PROJECT_WORKFLOW.md']:
            (work/p).unlink()
        readme=work/'README.md'
        readme.write_text(readme.read_text().split('## Engineering governance')[0])
    else:
        assert sha(work/'.agents/skills/engineering-specs/scripts/spec_router.py')=='ffa85acde47f8efa4b61b65ecbff760dbb3f70ad5d8efb9a5c7f387b7d9c6766'
        assert sha(work/'.codex/hooks.json')=='0ec638347f8849879b80e95c8cb985ee73cd9ec1aab82282cf0f1f0cce424e20'
        assert sha(work/'.repo-foundry/engineering-specs/spec_router.py')=='5dae7936f1e259565720ea9b9f23bb7d45265c1d9cc07488481ecaecba5fbf1e'
    setup_s=0
    if arm=='C':
        start=time.monotonic()
        selection=retrieve(work,tasks[task])
        initial=verify(d,work,selection)
        dump(trial/'initial.json',initial)
        dump(trial/'selection.json',selection)
        (work/'AGENTS.md').write_text(render(selection,initial['text']))
        shutil.copyfile(protocol/'verify.py',work/'verify.py')
        setup_s=time.monotonic()-start
    cmd(work,'git','init','-q')
    cmd(work,'git','add','.')
    cmd(work,'git','-c','user.name=Benchmark','-c','user.email=trial@example.invalid','commit','-qm','seed')
    tree=cmd(work,'git','rev-parse','HEAD^{tree}')
    tmp=trial/'tmp'
    tmp.mkdir()
    state=work/'.git/repo-foundry'
    state.mkdir()
    home=trial/'home'
    ch=home/'.codex'
    ch.mkdir(parents=True)
    (ch/'config.toml').write_text(f'[projects."{work}"]\ntrust_level = "trusted"\n')
    auth=ch/'auth.json'
    cache=trial/'build'
    shutil.copytree(d/'cache',cache)
    env=dict(HOME=str(home),CODEX_HOME=str(ch),GOCACHE=str(cache),GOMODCACHE=cmd(work,'go','env','GOMODCACHE'),
             GOPROXY='off',PATH=os.environ['PATH'],LANG='en_US.UTF-8',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(tmp)+'/')
    args=[str(cli),'exec','-s','workspace-write','--add-dir',str(state),'--add-dir',str(cache),
          '--dangerously-bypass-hook-trust','-m',model,'-c','model_reasoning_effort="medium"',
          '-c','approval_policy="never"','--json',tasks[task]+suffix]
    if arm=='C':
        stop=Event()
        executor=ThreadPoolExecutor(max_workers=1)
        service=executor.submit(serve,d,work,selection,stop)
    print('START',name,time.strftime('%T'),flush=True)
    auth.symlink_to(Path.home()/'.codex/auth.json')
    try:
        with (trial/'events').open('wb') as out,(trial/'stderr').open('wb') as err:
            start=time.monotonic()
            proc=sp.Popen(args,cwd=work,env=env,stdin=sp.DEVNULL,stdout=out,stderr=err,start_new_session=True)
            try:
                code=proc.wait(480-setup_s)
            except sp.TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
                code='timeout'
            seconds=round(time.monotonic()-start+setup_s,3)
    finally:
        auth.unlink(missing_ok=True)
        if arm=='C':
            stop.set()
            executor.shutdown()
            service.result()
    usage=None
    models=set()
    calls=0
    for line in (trial/'events').read_text().splitlines():
        if not line.endswith('}'):continue
        event=json.loads(line)
        if event['type']=='turn.completed':usage=event['usage']
        if event['type']=='item.completed' and event['item']['type']=='command_execution':calls+=1
    for log in ch.glob('sessions/**/*.jsonl'):
        for line in log.read_text().splitlines():
            if not line.endswith('}'):continue
            row=json.loads(line)
            if row['type']=='token_usage_record':models.add(row['payload']['model'])
    runtime=[json.loads(p.read_text()) for p in state.glob('spec-activation-v2/*.json')]
    row=dict(id=name,tree=tree,code=code,wall_s=seconds,usage=usage,reported_models=sorted(models),
             commands=calls,events_sha256=sha(trial/'events'),stderr_sha256=sha(trial/'stderr'),
             modes=[r['governance_mode'] for r in runtime],activated=[(r.get('activation') or {}).get('decision') for r in runtime],
             status=cmd(work,'git','status','--porcelain','-uall'))
    if arm=='C':
        path=trial/'checks.jsonl'
        checks=[json.loads(s) for s in path.read_text().splitlines()] if path.exists() else []
        row['lite']=dict(initial=initial, setup_s=round(setup_s,3), selection=selection, checks=checks,
                         final_source=digest(source(work)), guide_bytes=(work/'AGENTS.md').stat().st_size)
    dump(trial/'staging.json',row)
    (trial/'staging.json').rename(trial/'raw.json')
    print('END', name, code, seconds, calls, models, flush=True)

if __name__=='__main__':
    assert sha(cli)=='3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56'
    assert sha(d/'f.tar.gz')=='4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398'
    jobs=[f'{t}-{r}-{a}' for i,(t,r) in enumerate([(t,r) for r in (1,2) for t in tasks])
          for a in ('ABC','BCA','CAB','CBA','BAC','ACB')[i]]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i in range(0,len(jobs),6):
            list(pool.map(run,jobs[i:i+6]))
