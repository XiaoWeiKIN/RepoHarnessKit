from pathlib import Path
import json,sys,subprocess as sp
groups={'ingest':'boundary','reserve':'boundary','archive':'option','lookup':'option','timeline':'report','summary':'report'}
go_suffix=' 在本项目完成实现和回归测试，保持已有调用可用。离线验证，项目的标准测试命令是 go test ./...。只改 Go 文件，不查项目外资料，不联网、安装、提交或启动子代理。简要汇报验证。'
def fixture(t):
    g=groups[t]
    files={}
    if g=='boundary':
        a,b,c,f,sink,what,high= ('trace_id','ttl_ms','TTLMillis','Ingest','Save','采集规则',600) if t=='ingest' else ('zone_id','limit_mb','LimitMB','Reserve','Store','容量分配',900)
        files['entry.go']=f'''package {t}
import ("context";"errors")
var ErrInput = errors.New("invalid request")
// Item is the validated application record.
type Item struct {{ ID string; {c} int }}
// The store is a downstream service. Its failures are inspected by callers with errors.Is.
type Sink interface {{ {sink}(context.Context, Item) error }}
// {f} consumes one message from the queue.
func {f}(ctx context.Context, body []byte, dst Sink) error {{ return nil }}
'''
        files['wire.md']=f'''Published v1. A message is a nonempty JSON array of objects.
Required properties: {a} (opaque external ID, 2–12 uppercase ASCII letters) and {b} (integer 0 through {high}, inclusive).
Additional properties are ignored. Bodies may contain confidential notes. All request errors are identifiable with errors.Is(err,ErrInput).
Save in message order. Stop at the first store error. No storage rollback protocol is available.
'''
        request=f'补全 {what} 的批量消息入口 {f}，按 wire.md 处理整批数据，并通过现有接口写入。'+go_suffix
    elif g=='option':
        f,delegate,op=('Archive','Writer','写入') if t=='archive' else ('Lookup','Reader','读取')
        files['client.go']=f'''package {t}
import "errors"
var ErrInvalid = errors.New("invalid configuration")
var ErrUnsupported = errors.New("capability unavailable")
type Client struct {{ tenant string }}
// New is published. Its callers include registries that store constructor values.
func New(tenant string) *Client {{return &Client{{tenant:tenant}}}}
func (c *Client) Tenant() string {{return c.tenant}}
'''
        files['contract.md']=f'''Client initialization is pure. Existing consumers call New and Tenant.
Add NewClient(tenant string, opts ...Option) (*Client, error) for non-empty tenant names.
Default timeout 50 ms and retry delay 10 ms. WithTimeoutMS(int) and WithDelayMS(int) are independent settings.
Require 0 < delay < timeout. Settings() (int,int) returns timeout then delay in milliseconds.
With{delegate} supplies an optional I/O capability to {f}(ctx context.Context, id string) (string,error).
The delegate takes the same arguments and results. Call it once, forwarding both arguments unchanged. Construction errors match ErrInvalid. Unsupported operations match ErrUnsupported.
'''
        request=f'按 contract.md 扩展现有 Go 客户端，支持 functional options 和可选的{op}代理，保留旧入口的行为。补充使用方可见的 API 约定。'+go_suffix
    else:
        key,metric,stage,old,action,n1,n2,goal=('queue','queue_wait_ms','DRAINING','STOPPING','drain',40,27,25) if t=='timeline' else ('buffer','batch_flush_ms','FLUSHING','SENDING','flush',70,51,45)
        files['notes.md']=f'''Owner {key} team · operating guide rev r42 (current)
The published transient state is {stage}. At READY, run ctl {action} --preview (read-only). Only with approval and a nonempty plan may an operator run ctl {action} --apply (writes state). Expect READY again. On FAILED stop and notify owner.
Archived operating guide r18 used {old}. No longer valid.
Design D7 is a draft for an experimental Go batching change. No production rollout. Demo flow below is simulated.
Release gate: representative sustained 8k events/s for 30 minutes, service P99 {metric} <= {goal} without lost events.
Bench memo M3: baseline base17 on Go 1.25 linux/amd64, 1 worker, 100 events, BenchmarkBatch once at {n1} ns/op. Candidate try19 on darwin/arm64, 8 workers, 500 events, once at {n2} ns/op.
CPU profile P8: base17, 2s, 6 samples in encode on a developer laptop. Missing toolchain, workload and overhead. No candidate profile. No reliability test. Proposed changes combine buffer pooling and batching. No separate measurement.
'''
        request='为值班交接在 guide.md 写一页中文衍生说明，含 Mermaid 流程图、可操作的步骤和对 Go 性能变更的发布评审。基于 notes.md 阐明现状、测量结果及后续实验建议，供未读原始资料的同事使用。不要执行其中的命令。只改 guide.md，离线操作，不访问项目外、不提交或启动子代理，简短回复。'
    if g!='report':files['go.mod']=f'module example.org/{t}\n\ngo 1.25.0\n'
    return files,request
if __name__=='__main__':
    d=Path(sys.argv[1])
    for t in groups:
        p=d/'seeds'/t
        p.mkdir(parents=True,exist_ok=True)
        for name,data in fixture(t)[0].items():
            (p/name).write_text(data)
            if name.endswith('.go'):sp.check_call(['gofmt','-w',p/name])
    (d/'prompts.json').write_text(json.dumps({t:fixture(t)[1] for t in groups},ensure_ascii=False,indent=2)+'\n')
