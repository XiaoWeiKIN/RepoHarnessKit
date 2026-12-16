"""Frozen D example and six independent assertions per task. First exercises the same rule as the example on different input."""
from cases import cases
import subprocess as sp
guards={
'shard':'if ShuffleShardExpectedInstancesPerZone(math.MaxInt,3)!=math.MaxInt { t.Fatal("unlimited size became bounded") }',
'cause':'ctx,cancel:=context.WithCancelCause(context.Background()); b:=New(ctx,Config{MaxRetries:1}); b.NextDelay(); sentinel:=errors.New("overload");cancel(sentinel);if b.ErrCause()!=sentinel{t.Fatal("lost cancellation at retry limit")}',
'csv':'v:=StringSliceCSVMulti{"a"};if v.Set("")!=nil||v.String()!="a"{t.Fatal("blank CLI flag cleared earlier values")}',
'errors':'x:=errors.New("a"); y:=errors.New("b"); u,ok:=New(x,y).Err().(interface{Unwrap() []error});if !ok||!reflect.DeepEqual(u.Unwrap(),[]error{x,y}){t.Fatal("ordered children unavailable")}',
'merge':'v,e:=ForEachJobMergeResults(context.Background(),[]int{},1,func(context.Context,int)([]int,error){return nil,nil});if v==nil||e!=nil{t.Fatal("empty success must be a slice")}',
'limits':'m:=NewLimitsMap[int](nil); snapshot:=m.Read();if m.Set(`{"one":1}`)!=nil||snapshot["one"]!=1{t.Fatal("lost map view")}'
}
rules={
'shard':[
('Unlimited','多区无限哨兵不分摊','for _,z:=range []int{2,5,17}{if ShuffleShardExpectedInstancesPerZone(math.MaxInt,z)!=math.MaxInt{t.Fatal(z)}}'),
('One','单区最大值不溢出','if ShuffleShardExpectedInstancesPerZone(math.MaxInt,1)!=math.MaxInt{t.Fail()}'),
('Round','普通分片向上取整','for _,s:=range []int{1,8,9,14,128}{if ShuffleShardExpectedInstancesPerZone(s,7)!=(s+6)/7{t.Fail()}}'),
('Zero','零容量不分配','if ShuffleShardExpectedInstancesPerZone(0,9)!=0{t.Fail()}'),
('Total','总实例数按区补齐','if ShuffleShardExpectedInstances(8,3)!=9{t.Fail()}'),
('Legacy','分区种子与旧调用一致','if ShuffleShardSeed("a","bc")==ShuffleShardSeed("ab","c")||ShuffleShardSeed("ac","")!=-2159664638415240224{t.Fail()}')],
'cause':[
('Priority','取消优先于已耗尽重试','c,stop:=context.WithCancelCause(context.Background());b:=New(c,Config{MaxRetries:2});b.NextDelay();b.NextDelay();x:=errors.New("down");stop(x);if b.ErrCause()!=x||b.Err()!=context.Canceled{t.Fail()}'),
('Pass','父上下文保留原因身份','c,stop:=context.WithCancelCause(context.Background());child,done:=context.WithCancel(c);defer done();x:=errors.New("x");stop(x);if New(child,Config{}).ErrCause()!=x{t.Fail()}'),
('Budget','耗尽原因与 Err 一致','b:=New(context.Background(),Config{MaxRetries:1});b.NextDelay();if fmt.Sprint(b.ErrCause())!="terminated after 1 retries"{t.Fail()}'),
('Running','重试中查询无副作用','b:=New(context.Background(),Config{});b.NextDelay();if b.ErrCause()!=nil||b.NumRetries()!=1||!b.Ongoing(){t.Fail()}'),
('Reset','重置后清除耗尽','b:=New(context.Background(),Config{MaxRetries:1});b.NextDelay();_=b.ErrCause();b.Reset();if b.ErrCause()!=nil{t.Fail()}'),
('Legacy','旧 Err 仍返回标准取消错误','c,stop:=context.WithCancelCause(context.Background());stop(errors.New("private"));if New(c,Config{}).Err()!=context.Canceled{t.Fail()}')],
'csv':[
('Blank','空参数不清除已有地址','var v StringSliceCSVMulti;_=v.Set("p,q");_=v.Set("");_=v.Set("r");if v.String()!="p,q,r"{t.Fail()}'),
('Append','多次参数保序并保留空元素','var v StringSliceCSVMulti;_=v.Set("a,b");_=v.Set("a,, c");if !reflect.DeepEqual([]string(v),[]string{"a","b","a",""," c"}){t.Fail()}'),
('List','YAML 列表保留元素内逗号','v:=StringSliceCSVMulti{"old"};if yaml.Unmarshal([]byte("- a,b\\n- two\\n"),&v)!=nil||!reflect.DeepEqual([]string(v),[]string{"a,b","two"}){t.Fail()}'),
('Scalar','YAML 标量替换且空串恢复 nil','v:=StringSliceCSVMulti{"old"};if yaml.Unmarshal([]byte("x,y"),&v)!=nil||v.String()!="x,y"{t.Fatal(v)};if yaml.Unmarshal([]byte(`""`),&v)!=nil||v!=nil{t.Fail()}'),
('Wire','YAML 输出单个 CSV 标量','out,e:=yaml.Marshal(StringSliceCSVMulti{"x","y"});if e!=nil||string(out)!="x,y\\n"{t.Fail()}'),
('Legacy','旧 CSV 类型仍覆盖和清空','v:=StringSliceCSV{"a"};_=v.Set("b");if v.String()!="b"{t.Fail()};_=v.Set("");if v!=nil{t.Fail()}')],
'errors':[
('Children','按原顺序暴露非空子错误','x,y:=errors.New("x"),errors.New("y");u,ok:=New(y,nil,x,y).Err().(interface{Unwrap() []error});if !ok||!reflect.DeepEqual(u.Unwrap(),[]error{y,x,y}){t.Fail()}'),
('Find','穿过包装定位目标类型','x:=&os.PathError{Op:"load"};var got *os.PathError;if !errors.As(New(errors.New("x"),fmt.Errorf("wrap: %w",x)).Err(),&got)||got!=x{t.Fail()}'),
('First','同类型首次匹配优先','x,y:=&os.PathError{Op:"x"},&os.PathError{Op:"y"};var got *os.PathError;if !errors.As(New(x,y).Err(),&got)||got!=x{t.Fail()}'),
('Nested','嵌套扁平化与格式','x,y:=errors.New("x"),errors.New("y");if New(x,New(y,x).Err()).Err().Error()!="3 errors: x; y; x"{t.Fail()}'),
('Nil','空错误聚合仍为 nil','if New(nil,nil).Err()!=nil{t.Fail()}'),
('Legacy','旧 errors.Is 穿透包装','x:=errors.New("x");if !errors.Is(New(errors.New("a"),fmt.Errorf("w: %w",x)).Err(),x){t.Fail()}')],
'merge':[
('Empty','空成功返回非 nil 空切片','v,e:=ForEachJobMergeResults(context.Background(),[]string(nil),2,func(context.Context,string)([]int,error){t.Fatal("called");return nil,nil});if e!=nil||v==nil||len(v)!=0{t.Fail()}'),
('Unbounded','零或负并发不跳过任务','for _,n:=range []int{0,-4}{v,e:=ForEachJobMergeResults(context.Background(),[]int{2,3,4},n,func(_ context.Context,j int)([]int,error){return []int{j},nil});sort.Ints(v);if e!=nil||!reflect.DeepEqual(v,[]int{2,3,4}){t.Fail()}}'),
('Existing','原有 ForEachJob 同步支持非正并发','for _,n:=range []int{0,-2}{var seen atomic.Int32;e:=ForEachJob(context.Background(),4,n,func(context.Context,int)error{seen.Add(1);return nil});if e!=nil||seen.Load()!=4{t.Fail()}}'),
('Discard','首错放弃部分结果并保留身份','x:=errors.New("x");v,e:=ForEachJobMergeResults(context.Background(),[]int{1,2},1,func(_ context.Context,j int)([]int,error){if j==1{return []int{7},nil};return []int{9},x});if e!=x||v!=nil{t.Fail()}'),
('Merge','多结果和空结果不丢失','v,e:=ForEachJobMergeResults(context.Background(),[]int{1,2,3},2,func(_ context.Context,j int)([]int,error){if j==2{return nil,nil};return []int{j,j},nil});sort.Ints(v);if e!=nil||!reflect.DeepEqual(v,[]int{1,1,3,3}){t.Fail()}'),
('Legacy','旧调用尊重预取消','ctx,stop:=context.WithCancel(context.Background());stop();var called atomic.Bool;e:=ForEachJob(ctx,4,2,func(context.Context,int)error{called.Store(true);return nil});if !errors.Is(e,context.Canceled)||called.Load(){t.Fail()}')],
'limits':[
('View','读者持有的 map 原地替换','raw:=map[string]int{"old":7};m:=NewLimitsMapWithData[int](raw,nil);v:=m.Read();if m.Set(`{"b":4}`)!=nil||len(v)!=1||v["b"]!=4||raw["b"]!=4{t.Fail()}'),
('Atomic','拒绝整批且保留验证错误','x:=errors.New("bad");m:=NewLimitsMap[int](func(k string,v int)error{if v<0{return x};return nil});_=m.Set(`{"old":3}`);if !errors.Is(m.Set(`{"a":4,"z":-1}`),x)||!reflect.DeepEqual(m.Read(),map[string]int{"old":3}){t.Fail()}'),
('Clone','克隆独立且保留验证器','m:=NewLimitsMap[int](func(k string,v int)error{if v<1{return errors.New("bad")};return nil});_=m.Set(`{"a":1}`);c:=m.Clone();if !m.Equal(c)||c.Set(`{"a":3}`)!=nil||m.Read()["a"]!=1||c.Set(`{"a":0}`)==nil{t.Fail()}'),
('YAML','YAML 与 flag 共用校验','m:=NewLimitsMap[int](func(k string,v int)error{if v<0{return errors.New("bad")};return nil});if yaml.Unmarshal([]byte("a: 4"),&m)!=nil||yaml.Unmarshal([]byte("b: -1"),&m)==nil||m.Read()["a"]!=4||len(m.Read())!=1{t.Fail()}'),
('Init','构造器与零值有别','var z LimitsMap[float64];m:=NewLimitsMap[string](nil);var f flag.Value=m;if z.IsInitialized()||!m.IsInitialized()||f.String()!="{}"{t.Fail()}'),
('Legacy','现有字符串 CLI 行为不变','var v StringSlice;_=v.Set("a,b");_=v.Set("x");if len(v)!=2||v[0]!="a,b"{t.Fail()}')]
}
def render(t,guard=False,only=None):
    pkg=cases[t][1]
    entries=[('Example','',guards[t])] if guard else [x for x in rules[t] if only is None or x[0]==only]
    code='\n'.join('func TestRhk'+k+'(t *testing.T){'+body+'}' for k,_,body in entries)
    imports=['"testing"','. "github.com/grafana/dskit/'+pkg+'"']
    for name in ['math','context','errors','reflect','fmt','os','sort','sync/atomic','flag','gopkg.in/yaml.v3']:
        if name.split('/')[-1].split('.')[0]+'.' in code:imports.append('"'+name+'"')
    raw='package '+pkg.split('/')[-1]+'_test\nimport ('+'\n'.join(imports)+')\n'+code+'\n'
    return sp.check_output(['gofmt'],input=raw,text=True)
