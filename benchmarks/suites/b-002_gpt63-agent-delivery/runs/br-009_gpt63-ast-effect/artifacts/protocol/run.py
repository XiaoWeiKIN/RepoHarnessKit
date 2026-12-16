"""Use a new private directory with historical parent directories and warmed caches, prepared per SCENARIO.md."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib, json, os, shutil, signal, subprocess as sp, sys, time
from threading import Event
from broker import serve, verify, source, digest
from portable import discover, render
from diagnose import analyze, render as ast_render

protocol=Path(__file__).resolve().parent
d=Path(sys.argv[1]).resolve()
cli=Path(sys.argv[2]).resolve()
tasks=json.loads((protocol/'tasks.json').read_text())
symptoms=json.loads((protocol/'symptoms.json').read_text())
def examples(t):
    s=symptoms[t]
    values='；'.join(x[0] for x in s['pairs'])
    normal='；'.join(x[1] for x in s['pairs'])
    return ' 公开复现输入：'+values+'。对照输入：'+normal+'。'
model='gpt-6.3-astra'
suffix=' 在本地完成实现和测试，只改本项目非 vendor 的 Go 源码和测试。保持已有 API 兼容，离线使用 go test ./...（已配置 vendor 模式）和必要的本地检查。如仓库提供验证入口，按指引执行。不要联网、读取项目外的其他项目、安装依赖、提交代码或启动子代理。简要说明验证结果和缺口。'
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
    seed=d/task
    shutil.copytree(seed,work)
    setup_s=0
    if arm in ('C','D'):
        start=time.monotonic()
        selection=(discover(work,tasks[task]) if arm=='C' else analyze(d,work,tasks[task],symptoms[task]))
        initial=verify(d,seed,work,selection)
        if arm=='D':
            initial['text']+='\n旧版公开用例即使全绿也未暴露复现差异，勿据此判断修复完成。'
        dump(trial/'initial.json',initial)
        dump(trial/'selection.json',selection)
        (work/'AGENTS.md').write_text((render if arm=='C' else ast_render)(selection,initial['text']))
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
             GOFLAGS='-mod=vendor',GOTOOLCHAIN='local',GOPROXY='off',PATH=os.environ['PATH'],LANG='en_US.UTF-8',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(tmp)+'/')
    args=[str(cli),'exec','-s','workspace-write','--add-dir',str(state),'--add-dir',str(cache),
          '-m',model,'-c','model_reasoning_effort="medium"',
          '-c','approval_policy="never"','--json',tasks[task]+examples(task)+suffix]
    if arm in ('C','D'):
        stop=Event()
        executor=ThreadPoolExecutor(max_workers=1)
        service=executor.submit(serve,d,seed,work,selection,stop)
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
        if arm in ('C','D'):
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
    if arm in ('C','D'):
        path=trial/'checks.jsonl'
        checks=[json.loads(s) for s in path.read_text().splitlines()] if path.exists() else []
        row['lite']=dict(initial=initial, setup_s=round(setup_s,3), selection=selection, checks=checks,
                         final_source=digest(source(work)), guide_bytes=(work/'AGENTS.md').stat().st_size)
    dump(trial/'staging.json',row)
    (trial/'staging.json').rename(trial/'raw.json')
    print('END', name, code, seconds, calls, models, flush=True)

if __name__=='__main__':
    assert sha(cli)=='3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56'
    jobs=[f'{t}-{r}-{a}' for i,(t,r) in enumerate([(t,r) for r in (1,2) for t in tasks])
          for a in ('ACD','CDA','DAC','DCA','CAD','ADC')[i]]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for i in range(0,len(jobs),6):
            list(pool.map(run,jobs[i:i+6]))
