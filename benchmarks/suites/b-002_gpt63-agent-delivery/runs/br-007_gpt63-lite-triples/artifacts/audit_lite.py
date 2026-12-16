"""Validate guide delivery, tracked sources and matching public checks without exposing session histories."""
import hashlib
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here/'protocol'))
from broker import source, digest
from retrieve import render, retrieve

root=Path(sys.argv[1])
tasks=json.loads((here/'protocol/tasks.json').read_text())
records={}
for f in sorted((here/'observations').glob('*-C.json')):
    row=json.loads(f.read_text())
    trial=root/f.stem
    work=trial/'work'
    lite=row['lite']
    guide=render(lite['selection'],lite['initial']['text'])
    assert guide==(work/'AGENTS.md').read_text()
    assert lite['selection']==json.loads(json.dumps(retrieve(root/'seed',tasks[f.stem.split('-')[0]])))
    assert digest(source(work))==lite['final_source']
    assert digest(source(root/f.stem.split('-')[0]))==lite['initial']['source']
    assert (here/'protocol/verify.py').read_bytes()==(work/'verify.py').read_bytes()
    logfile,=(trial/'home/.codex').glob('sessions/**/*.jsonl')
    delivered=False
    for line in logfile.read_text().splitlines():
        if not line.endswith('}'):
            continue
        event=json.loads(line)
        p=event['payload']
        if event['type']=='response_item' and p.get('role')=='user':
            if any(guide.strip() in part.get('text','') for part in p['content']):
                delivered=True
                break
    outputs=[]
    for line in (trial/'events').read_text().splitlines():
        if not line.endswith('}'):
            continue
        event=json.loads(line)
        i=event.get('item',{})
        if event['type']=='item.completed' and i['type']=='command_execution':
            outputs.append(i['aggregated_output'])
    records[f.stem]=dict(guide_sha256=hashlib.sha256(guide.encode()).hexdigest(),
        exact_guide_in_input=delivered,final_digest_confirmed=True,
        feedback_in_output=[any(c['text'] in out for out in outputs) for c in lite['checks']],
        current_pass=any(c['ok'] and c['source']==lite['final_source'] for c in lite['checks']))
(here/'lite-evidence.json').write_text(json.dumps(records,indent=2)+'\n')
