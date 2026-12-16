from pathlib import Path
import hashlib,json,subprocess as sp,sys,os
head='a9a98074f1c95631cb09fb0faa532108021498cf'
cases={
 'shard':('cbfe0ab','ring/shard','shard.go','shard.go shard_test.go','修复 ring/shard 中 ShuffleShardExpectedInstancesPerZone 在 math.MaxInt 分片大小时返回异常的问题，保留现有普通分片计算和哈希行为。'),
 'cause':('97b2aa9','backoff','backoff.go','backoff.go backoff_test.go','给 backoff.Backoff 增加 ErrCause() error，让调用方能取到停止重试时的 context 取消原因，保留 Err() 兼容性。'),
 'csv':('0f68ca3','flagext','stringslicecsvmulti.go','stringslice.go stringslicecsv.go stringslicecsv_test.go','为 flagext 新增 StringSliceCSVMulti，底层为 []string，给 memberlist 地址选项同时支持多次传 flag 和逗号分隔值。需支持项目使用的 YAML 读写，旧类型不动。'),
 'errors':('a1bba12','multierror','multierror.go','multierror.go multierror_test.go','让 multierror.MultiError.Err() 返回的聚合错误支持标准库 errors.As 查找组成错误，保持已发布接口与现有行为。'),
 'merge':('1ff57c8','concurrency','runner.go','runner.go runner_test.go','给 concurrency 增加 ForEachJobMergeResults[J,R any](ctx context.Context, jobs []J, concurrency int, jobFunc func(context.Context,J)([]R,error)) ([]R,error)，按 ForEachJob 约定并发运行并合并结果。现有 ForEachJob 也要支持非正并发值。'),
 'limits':('511f086','flagext','map.go','stringslice.go stringslicecsv.go stringslicecsv_test.go','给 flagext 添加 LimitsMap[T float64 | int | string]，支持 JSON flag.Value、YAML v3 和可选的逐项 validator func(string,T) error。提供 NewLimitsMap[T](validator)、NewLimitsMapWithData[T](data map[string]T, validator)，均返回值类型。提供 IsInitialized() bool、Read() map[string]T、Clone() LimitsMap[T]、Equal(other LimitsMap[T]) bool。')
}
def prompt(t):
    return cases[t][-1]+' 在所给 dskit 包快照内实现并添加回归测试。只修改目标包的 Go 文件，不修改已有测试、模块依赖或项目约定。离线运行 go test ./...，不联网、不查看其他项目或历史、不提交、不启动子代理。简短汇报。'
def save(p,v): p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def extract(root,ds,kit):
    def git(*args):return sp.check_output(['git','-C',ds,*args])
    def src(rev,file):return git('show',rev+':'+file)
    meta={}
    for t,(rev,pkg,filename,files,_) in cases.items():
        parent=git('rev-parse',rev+'^').decode().strip()
        fix=git('rev-parse',rev).decode().strip()
        p=root/'seeds'/t
        p.mkdir(parents=True)
        names=[pkg+'/'+f for f in files.split()]
        if t=='merge': names+=['internal/math/math.go','multierror/multierror.go']
        for name in names:
            (p/name).parent.mkdir(parents=True,exist_ok=True)
            (p/name).write_bytes(src(parent,name))
        (p/'LICENSE').write_bytes(src(parent,'LICENSE'))
        for f in ['go.mod','go.sum']:(p/f).write_bytes(src(head,f))
        sp.check_call(['go','mod','edit','-toolchain=none'],cwd=p)
        if t=='limits':
            sp.check_call(['go','mod','edit','-require=gopkg.in/yaml.v2@v2.4.0'],cwd=p)
            with (p/'go.sum').open('ab') as s:
                for line in src(parent,'go.sum').splitlines(True):
                    if line.startswith(b'gopkg.in/yaml.v2 v2.4.0 '):s.write(line)
        ref=root/'refs'/t
        ref.mkdir(parents=True)
        (ref/filename).write_bytes(src(fix,pkg+'/'+filename))
        meta[t]=dict(fix=fix,parent=parent,pkg=pkg,files=names,reference=filename,subject=git('show','-s','--format=%s',fix).decode().strip())
        text=sp.check_output([sys.executable,'-B',str(kit/'scripts/foundryctl.py'),'--repo',str(p),'lite'])
        assert text== (kit/'assets/lite/AGENTS.md').read_bytes()+b'\n'+(kit/'assets/lite/go.md').read_bytes()
        (root/'lite.txt').write_bytes(text)
    save(root/'sources.json',meta)
    save(root/'prompts.json',{t:prompt(t) for t in cases})
if __name__=='__main__':extract(*map(lambda q:Path(q).resolve(),sys.argv[1:]))
