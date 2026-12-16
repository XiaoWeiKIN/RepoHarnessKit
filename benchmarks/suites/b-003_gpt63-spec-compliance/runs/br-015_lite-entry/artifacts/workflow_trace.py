"""Check actual model-visible user context and reconstruct usage from private logs."""
import json
def observe(p,t,arm,expected):
    log,=(p/'home/.codex').glob('sessions/**/*.jsonl')
    usage=[]
    texts=[]
    for line in log.read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        v=e['payload']
        if e['type']=='response_item' and v.get('role') in ('user','developer'):
            texts.extend(x['text'] for x in v.get('content',[]) if 'text' in x)
        if e['type']=='token_usage_record':
            u=v['usage']
            usage.append([u['input_tokens'],u['cached_input_tokens'],u['output_tokens']])
    first=usage[0]
    assert not (p/'work/.git/repo-foundry').exists()
    return dict(visible=any(expected.strip() in x for x in texts),first_tokens=first[0]-first[1]+first[2],
        usage_sum=[sum(col) for col in zip(*usage)],per_response=usage)
