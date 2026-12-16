"""Extract public workflow evidence from private CLI records without copying transcript content."""
import json,hashlib,re
from pathlib import Path
def observe(p,t,arm,expected):
    logs=list((p/'home/.codex').glob('sessions/**/*.jsonl'))
    assert len(logs)==1
    bodies=[]
    usage=[]
    retries=0
    for line in logs[0].read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        v=e['payload']
        if e['type']=='response_item' and v.get('role')=='developer':
            bodies.extend(x['text'] for x in v.get('content',[]) if 'text' in x)
        if e['type']=='token_usage_record':
            u=v['usage']
            usage.append([u['input_tokens'],u['cached_input_tokens'],u['output_tokens']])
        if e['type']=='event_msg' and v.get('type')=='item_completed':
            i=v.get('item',{})
            if i.get('type')=='HookPrompt' and 'ROUTER_HANDOFF_INCOMPLETE' in str(i):retries+=1
    records=list((p/'work/.git/repo-foundry').glob('spec-activation-v2/*.json'))
    assert len(records)==int(arm!='A'),(p,len(records))
    rt=json.loads(records[0].read_text()) if records else {}
    decision=rt.get('activation') or {}
    capsule=decision.get('capsule') or {}
    entry=[x for x in bodies if 'Adaptive Explore mode is active' in x]
    assert bool(entry)==(arm!='A'),(p,'missing Hook entry')
    seen=any('Advisory reminders only.' in x and expected in x for x in entry)
    index=any('Current locked routing index:' in x for x in entry)
    assert arm=='H' or not seen
    assert arm!='B' or index
    stream=(p/'events').read_text()
    total=[sum(col) for col in zip(*usage)]
    first=usage[0]
    return dict(hook=bool(entry),view='focus' if seen else 'index' if index else 'other' if entry else 'native',
        developer_hook_bytes=len(entry[0].encode()) if entry else 0,visible=seen,expected_hint_ids=re.findall(r'[A-Z][A-Z0-9-]+-\d{3}',expected) if arm=='H' else [],
        mode=rt.get('governance_mode'),activation=decision.get('decision'),capsule_bytes=capsule.get('bytes',0),
        direct=[r['id'] for r in decision.get('direct_requirements',[])],resolved=[r['id'] for r in decision.get('resolved_requirements',[])],
        epoch=rt.get('context_epoch'),delivered=bool(decision) and rt.get('context_epoch')==rt.get('context_injected_epoch'),
        budget_events=stream.count('ROUTER_CONTEXT_BUDGET_EXCEEDED: capsule is'),handoff_retries=retries,
        blocks=(p/'stderr').read_text().count('blocked by PreToolUse hook'),
        first_tokens=first[0]-first[1]+first[2],usage_sum=total,per_response=usage)
