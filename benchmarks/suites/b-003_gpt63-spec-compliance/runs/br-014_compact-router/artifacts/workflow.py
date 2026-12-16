"""Exploratory task lifecycle diagnostics, separate from the frozen rubric."""
import json,sys,re,hashlib
from pathlib import Path
from collections import Counter
root=Path(sys.argv[1]).resolve()
def read(name):return json.loads((root/name).read_text())
def rows():
    out={}
    for name,t,v,arm in read('jobs.json'):
        if not (root/'observations'/(name+'.json')).is_file():continue
        r=read('observations/'+name+'.json')
        tr=r['trace']
        p=root/name
        states=list((p/'work/.git/repo-foundry/spec-activation-v2').glob('*.json'))
        act=json.loads(states[0].read_text()).get('activation') if states else None
        act=act or {}
        counts=tr['per_response']
        responses=0
        first=None
        method=None
        logs,=(p/'home/.codex').glob('sessions/**/*.jsonl')
        for l in logs.read_text().splitlines():
            if not l.endswith('}'):continue
            e=json.loads(l);q=e['payload']
            if e['type']=='token_usage_record':responses+=1
            if first!=None or e['type']!='event_msg' or q.get('type')!='item_completed':continue
            i=q['item']
            if i['type']=='FileChange' and i.get('status')=='completed':
                first=responses;method='patch'
            elif i['type']=='CommandExecution' and i.get('exit_code')==0:
                cmd=i['command'][-1]
                if re.search(r'write_text\(|write_bytes\(|\.write\(|sed -i|\btee\s|>\s*(?:\./)?[\w.-]+\.(?:go|md)\b|gofmt -w',cmd):
                    first=responses;method='shell'
        assert responses==len(counts)
        def total(a):return sum(x-y+z for x,y,z in a)
        # Exclude the response containing the first observed edit tool call.
        pre=total(counts[:first-1]) if first else None
        detail=dict(first_edit_response=first,method=method,before_edit=pre,total=total(counts),
                    resolved=tr['resolved'],whole=act.get('whole_specs',[]),activation_sha256=(act.get('capsule') or {}).get('sha256'),
                    commands_ok=sorted(set(x['command'] for x in tr['router_commands'] if not x['exit'])),
                    command_counts=Counter(x['command'] for x in tr['router_commands']))
        out[name]=detail
    return out
data=rows()
(root/'workflow.json').write_text(json.dumps(data,indent=2)+'\n')
for name,r in data.items():print(name,r['method'],r['first_edit_response'],r['before_edit'],r['total'])
