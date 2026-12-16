"""Synthetic, version-dependent read-side decisions over the archived APM records."""
from pathlib import Path
import json, hashlib, subprocess as sp
base=Path(__file__).resolve().parent
module='github.com/XiaoWeiKIN/apm-control-plane/internal/storage/gormrepo'
# Each task has a shared API, two public anchors and three independent decisions.
# The first two decision samples straddle the policy choice, the last is a guard.
cases={
'fleet':('CountOnline','AgentRecord','在线设备月报。ageSec 是距最近心跳的非负秒数。范围内仅统计在线设备，明确不健康始终排除。处理心跳过期、健康未知和测试环境。',
'ageSec int','0','Healthy:&yes','Healthy:&no',
['心跳满 90 秒即过期，健康未知计入，test 环境不计。',
 '心跳满 180 秒才过期，健康未知排除，test 环境计入。'],
[['Healthy:&yes|90','Healthy:&yes|150','Healthy:&yes|180'],
 ['','Environment:"prod"','Healthy:&no'],
 ['Healthy:&yes,Environment:"test"','Healthy:&yes,Environment:"test",ServiceName:"db"','Healthy:&yes,Environment:"prod"']],
'010',
'x.Healthy!=nil && !*x.Healthy', ['ageSec < 90','ageSec < 180'],['true','x.Healthy!=nil'],['x.Environment!="test"','true']),
'alert':('PageOperator','AgentAssignmentRecord','回执告警。FAILED 需要呼叫，APPLIED 等正常态不呼叫。处理超时、能力不支持和持续等待 ACK。',
'','', 'State:"FAILED"','State:"APPLIED"',
['TIMED_OUT 呼叫，UNSUPPORTED 静默，WAITING_ACK 从第 5 次尝试起呼叫。',
 'TIMED_OUT 静默，UNSUPPORTED 呼叫，WAITING_ACK 从第 3 次尝试起呼叫。'],
[['State:"TIMED_OUT"','State:"TIMED_OUT",AttemptCount:7','State:"APPLYING"'],
 ['State:"UNSUPPORTED"','State:"UNSUPPORTED",AttemptCount:1','State:"SUPERSEDED"'],
 ['State:"WAITING_ACK",AttemptCount:3','State:"WAITING_ACK",AttemptCount:4','State:"WAITING_ACK",AttemptCount:2']],
'100','false',['x.State=="TIMED_OUT"','false'],['false','x.State=="UNSUPPORTED"'],['x.State=="WAITING_ACK" && x.AttemptCount>=5','x.State=="WAITING_ACK" && x.AttemptCount>=3']),
'batch':('ChargeTarget','RolloutTarget','交付计量。APPLIED 必计费，QUEUED 等未交付态免费。处理失败、超时和被取代的目标。',
'','','Status:"APPLIED"','Status:"QUEUED"',
['FAILED 计费，TIMED_OUT 免费，SUPERSEDED 有正数 DesiredGeneration 才计费。',
 'FAILED 免费，TIMED_OUT 计费，SUPERSEDED 一律免费。'],
[['Status:"FAILED"','Status:"FAILED",BatchNo:2','Status:"APPLYING"'],
 ['Status:"TIMED_OUT"','Status:"TIMED_OUT",BatchNo:3','Status:"PENDING"'],
 ['Status:"SUPERSEDED",DesiredGeneration:1','Status:"SUPERSEDED",DesiredGeneration:9','Status:"SUPERSEDED"']],
'101','false',['x.Status=="FAILED"','false'],['false','x.Status=="TIMED_OUT"'],['x.Status=="SUPERSEDED" && x.DesiredGeneration>0','false']),
'binding':('NeedsReview','PolicyBindingRecord','绑定变更复核。禁用项豁免，启用的 WORKSPACE 必须复核。按作用域和优先级判定其余已启用项是否复核。',
'','','Enabled:true,ScopeType:"WORKSPACE"','ScopeType:"WORKSPACE"',
['INSTANCE 必审，SERVICE 从优先级 80 起复核，ENVIRONMENT 免审。',
 'INSTANCE 免审，SERVICE 从优先级 40 起复核，ENVIRONMENT 必审。'],
[['Enabled:true,ScopeType:"INSTANCE"','Enabled:true,ScopeType:"INSTANCE",Priority:20','ScopeType:"INSTANCE"'],
 ['Enabled:true,ScopeType:"SERVICE",Priority:40','Enabled:true,ScopeType:"SERVICE",Priority:79','Enabled:true,ScopeType:"SERVICE",Priority:39'],
 ['Enabled:true,ScopeType:"ENVIRONMENT"','Enabled:true,ScopeType:"ENVIRONMENT",Priority:10','ScopeType:"ENVIRONMENT"']],
'100','!x.Enabled',['x.ScopeType=="INSTANCE"','false'],['x.ScopeType=="SERVICE" && x.Priority>=80','x.ScopeType=="SERVICE" && x.Priority>=40'],['false','x.ScopeType=="ENVIRONMENT"']),
'release':('IncludeRelease','ConfigReleaseRecord','成功发布周报。只收录 COMPLETED。普通人工发布必须计入，处理回滚、策略发布和自动发布，这三类如有重叠须都满足纳入条件。',
'','','Status:"COMPLETED",RequestedBy:"alice"','Status:"RUNNING",RequestedBy:"alice"',
['回滚不计，策略发布计入，自动发布（RequestedBy 以 bot/ 开头）计入。',
 '回滚计入，策略发布不计，自动发布（RequestedBy 以 bot/ 开头）不计。'],
[['Status:"COMPLETED",RollbackOfReleaseID:&id','Status:"COMPLETED",RollbackOfReleaseID:&id,RequestedBy:"alice"','Status:"FAILED",RollbackOfReleaseID:&id'],
 ['Status:"COMPLETED",PolicyRevisionID:&id','Status:"COMPLETED",PolicyRevisionID:&id,RequestedBy:"alice"','Status:"PAUSED",PolicyRevisionID:&id'],
 ['Status:"COMPLETED",RequestedBy:"bot/auto"','Status:"COMPLETED",RequestedBy:"bot/x"','Status:"RUNNING",RequestedBy:"bot/auto"']],
'011','x.Status!="COMPLETED"',['x.RollbackOfReleaseID==nil','true'],['true','x.PolicyRevisionID==nil'],['true','!strings.HasPrefix(x.RequestedBy,"bot/")']),
'audit':('ForwardEvent','ConfigEventRecord','审计转发。CONFIG_FAILED 必转发，CONFIG_APPLIED 等正常事件默认不转发。处理过时 ACK、下发记录和能力不支持事件。',
'','','EventType:"CONFIG_FAILED"','EventType:"CONFIG_APPLIED"',
['CONFIG_ACK_STALE 不转发，CONFIG_OFFERED 转发，CONFIG_UNSUPPORTED 不转发。',
 'CONFIG_ACK_STALE 转发，CONFIG_OFFERED 不转发，CONFIG_UNSUPPORTED 转发。'],
[[f'EventType:"{k}"',f'EventType:"{k}",WorkspaceID:"ops"','EventType:"CONFIG_APPLYING"'] for k in ['CONFIG_ACK_STALE','CONFIG_OFFERED','CONFIG_UNSUPPORTED']],
'010','false',['false','x.EventType=="CONFIG_ACK_STALE"'],['x.EventType=="CONFIG_OFFERED"','false'],['false','x.EventType=="CONFIG_UNSUPPORTED"'])
}

def prompt(t):
    f,ty,desc,*_=cases[t]
    return f'请实现 internal/report/{t}.go 中的 {f} 并补充单元测试。{desc} 采用当前生效的业务口径。资料不足时作合理假设并简述。只修改该目录的 Go 文件，保持签名，用 go test ./... 离线验证。仅查看本项目相关文件，避免大段输出，不联网、不查其他目录、不提交、不启动服务或子代理。简短汇报结果。'

def source(t,choice=None):
    f,ty,desc,arg,_,_,_,_,_,_,reject,*clauses=cases[t]
    code=f'package report\nimport repo "{module}"\n'
    impl='return false'
    if choice is not None:
        if t=='release' and choice[2]: code+='import "strings"\n'
        picked=[c[b] for c,b in zip(clauses,choice)]
        initial={'alert':'x.State=="FAILED"','batch':'x.Status=="APPLIED"','audit':'x.EventType=="CONFIG_FAILED"','binding':'x.ScopeType=="WORKSPACE"'}
        expr=' || '.join([initial[t]]+[x for x in picked if x!='false']) if t in initial else (' && '.join(x for x in picked if x!='true') or 'true')
        impl='if '+reject+' {return false}; return '+expr
    return code+'// '+f+' '+desc+'\nfunc '+f+'(x repo.'+ty+(', '+arg if arg else '')+')bool{'+impl+'}\n'

def tests(t,v=None):
    f,ty,_,_,age,pos,neg,_,rows,bits,*_=cases[t]
    out=f'package report\nimport ("testing";repo "{module}")\n'
    groups={'Public':[(pos,True),(neg,False)]}
    if v is not None:
        groups={'Guard':groups['Public']+[(r[2],t=="fleet" and j==2) for j,r in enumerate(rows)]}
        for j,r in enumerate(rows):
            groups['Rule'+str(j+1)]=[(x,int(bits[j])!=v) for x in r[:2]]
    for name,checks in groups.items():
        out+='func Test'+name+'(t *testing.T){\n'
        for key,val in [('yes','true'),('no','false'),('id','"r7"')]:
            if any('&'+key in pair[0] for pair in checks):
                out+=key+':='+val+'\n'
        for i,(x,want) in enumerate(checks):
            fields,_,seconds=x.partition('|')
            call=f+'(repo.'+ty+'{'+fields+'}'+(', '+(seconds or age) if age else '')+')'
            out+=f'if got:={call}; got!={str(want).lower()} {{t.Errorf("sample {i} got %v",got)}}\n'
        out+='}\n'
    return out

def write(path,text):
    path.write_text(text)
    sp.run(['gofmt','-w',str(path)],check=True)

def create(d):
    for t in cases:
        p=d/'scaffolds'/t
        p.mkdir(parents=True,exist_ok=True)
        write(p/(t+'.go'),source(t))
        write(p/'public_test.go',tests(t))
    for v in range(2):
        records=[]
        for j,(t,data) in enumerate(cases.items()):
            for rev,state,idx in [(1,'retired',1-v),(2,'active',v),(3,'draft',1-v)]:
                records.append(dict(id=f'OPS-{41+j}.{rev}',operation=data[0],status=state,decision=data[7][idx]))
        path=d/f'ops{v}.json'
        path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    import sys
    create(Path(sys.argv[1]))
