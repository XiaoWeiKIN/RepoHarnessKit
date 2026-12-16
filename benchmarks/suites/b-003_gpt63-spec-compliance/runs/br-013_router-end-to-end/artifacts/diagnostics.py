"""Account for CLI-reported usage. Command stdout bytes measure observable work, never billed tokens."""
from pathlib import Path
import json,re,sys,collections
d=Path(sys.argv[1]).resolve()
methods=['classify','candidates','requirements','activate','preflight','rehydrate','evidence','audit','status']
def group(cmd):
    ops=re.findall(r'spec_router\.py\s+([a-z]+)',cmd)
    if ops:return next((k for k in reversed(ops) if k in methods),'router_other')
    if any(s in cmd for s in ['docs/agent-guides','engineering-specs','AGENTS.md']):return 'guidance'
    return 'other'
def diag(name):
    p=d/name
    commands=[]
    edits=[]
    stages=collections.Counter()
    ids=set()
    start=None
    event_counts=collections.Counter()
    for line in (p/'events').read_text().splitlines():
        e=json.loads(line)
        if e['type']!='item.completed':continue
        item=e['item']
        if item['type']!='command_execution': continue
        cmd=item['command']
        kind=group(cmd)
        size=len(item.get('aggregated_output','').encode())
        commands.append([kind,item['exit_code'],size])
        stages[kind]+=size
    events,=(p/'home/.codex').glob('sessions/**/*.jsonl')
    first_change=None
    calls=0
    for line in events.read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        q=e['payload']
        if e['type']=='token_usage_record':calls+=1
        if e['type']!='event_msg' or q.get('type')!='item_completed': continue
        i=q['item']
        event_counts[i['type']]+=1
        if i['type']=='FileChange' and i.get('status')=='completed' and first_change==None:first_change=calls
    raw=json.loads((p/'raw.json').read_text())
    assert len(commands)==raw['commands']
    obs=json.loads((d/'observations'/(name+'.json')).read_text())
    tr=obs['trace']
    assert calls==len(tr['per_response'])
    assert tr['usage_sum']==[raw['usage'][key] for key in ['input_tokens','cached_input_tokens','output_tokens']]
    def net(v):return v[0]-v[1]+v[2]
    return dict(commands=commands,output_bytes=stages,first_filechange_after_responses=first_change,
                proxy_through_first_filechange=sum(map(net,tr['per_response'][:first_change])) if first_change else None,
                responses=calls,first=tr['first_tokens'],later=net(tr['usage_sum'])-tr['first_tokens'],
                router_count=sum(k in methods for k,x,z in commands),
                router_bytes=sum(stages[k] for k in methods),
                card_count=sum(k=='requirements' for k,x,z in commands),
                rehydrate_count=sum(k=='rehydrate' for k,x,z in commands),
                activation_bytes=tr['capsule_bytes'],modes=tr['mode'],budget_errors=tr['budget_events'],retries=tr['handoff_retries'])
if __name__=='__main__':
    jobs=json.loads((d/'jobs.json').read_text())
    data={name:diag(name) for name,*_ in jobs if (d/'observations'/(name+'.json')).is_file()}
    (d/'diagnostics.json').write_text(json.dumps(data,indent=2)+'\n')
    for arm in 'ABH':
        records=[data[j] for j,t,v,a in jobs if a==arm and j in data]
        if not records:continue
        print(arm,len(records),{k:sum(r[k] for r in records) for k in ['first','later','router_count','card_count','router_bytes','activation_bytes','budget_errors','retries']})
