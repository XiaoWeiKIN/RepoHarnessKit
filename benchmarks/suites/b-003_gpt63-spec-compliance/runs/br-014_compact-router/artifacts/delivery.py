"""Offline checks against actual response items. No trace text or answer key is exported."""
from pathlib import Path
import json,sys,hashlib,re,collections
root=Path(sys.argv[1]).resolve()
def sha(text):return hashlib.sha256(text.encode()).hexdigest()
def read(p):return json.loads(p.read_text())
def visible(text,chunks):
    # A CLI command may be returned via multiple consecutive PTY reads.
    return bool(text) and (text in ''.join(chunks) or text in '\n'.join(chunks))
def examine(p):
    stream=[json.loads(l) for l in (p/'events').read_text().splitlines() if l.endswith('}')]
    commands=[e['item'] for e in stream if e['type']=='item.completed' and e['item']['type']=='command_execution']
    data=read(next((p/'work/.git/repo-foundry/spec-activation-v2').glob('*.json')))
    act=data.get('activation') or {}
    capsule=act.get('capsule',{})
    log,=(p/'home/.codex').glob('sessions/**/*.jsonl')
    chunks=[]
    for line in log.read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        r=e['payload']
        if e['type']!='response_item':continue
        if r.get('role')=='developer':chunks.extend(x['text'] for x in r.get('content',[]) if 'text' in x)
        if r.get('type') in ['custom_tool_call_output','function_call_output']:
            payload=r.get('output',[])
            if isinstance(payload,str):chunks.append(payload)
            else:chunks.extend(x['text'] for x in payload if 'text' in x and not x['text'].startswith(('Script completed\n','Script running with cell ID','Script completed with cell')))
    rows=[]
    for cmd in commands:
        c=cmd['command']
        sign=re.search(r'spec_router\.py\s+(candidates|activate|preflight|rehydrate|evidence|requirements)\b',c)
        if not sign:continue
        method=sign.group(1)
        text=cmd.get('aggregated_output','')
        row=dict(kind=method,code=cmd['exit_code'],length=len(text.encode()),
            flags=re.findall(r'--(review|select|brief|capsule-only)\b',c))
        row['flags']=sorted(set(row['flags']))
        if method=='candidates' and '--review' in c:
            row['complete_review']=bool(re.search(r'End of review: \d+ candidate\(s\)\.',text)) and visible(text.rstrip(),chunks)
        if method=='rehydrate' and cmd['exit_code']==0:
            body=text
            if '--capsule-only' not in c:
                try:body=json.loads(text)['context'].split('Exact activation capsule rehydrated for this context epoch:\n\n')[-1]
                except (KeyError,ValueError):body=''
            row['digest_match']=sha(body)==capsule.get('sha256')
            row['model_visible']=row['digest_match'] and (visible(text.rstrip(),chunks) or visible(body,chunks))
        rows.append(row)
    return dict(mode=data['governance_mode'],capsule=capsule.get('sha256'),calls=rows,
        combined=any(x.get('complete_review') for x in rows),
        exact=any(x.get('model_visible') for x in rows),
        preflight=any(x['kind']=='preflight' and x['code']==0 for x in rows),
        brief_activate=any(x['kind']=='activate' and x['code']==0 and 'brief' in x['flags'] for x in rows),
        brief_evidence=any(x['kind']=='evidence' and x['code']==0 and 'brief' in x['flags'] for x in rows),
        raw=any(x['kind']=='rehydrate' and x['code']==0 and 'capsule-only' in x['flags'] for x in rows))
out={}
for name,t,v,a in read(root/'jobs.json'):
    if a!='A' and (root/name/'raw.json').is_file():
        r=examine(root/name)
        print(name,a,','.join(k for k,v in r.items() if v is True))
        out[name]=r
(root/'delivery.json').write_text(json.dumps(out,indent=2)+'\n')
