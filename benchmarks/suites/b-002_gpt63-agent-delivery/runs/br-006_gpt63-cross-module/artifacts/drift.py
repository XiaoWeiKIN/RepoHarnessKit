"""Post-hoc diagnostics. Repeat the same hidden drift assertion, without new agent attempts."""
from pathlib import Path
import json, sys, shutil, tempfile
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from check import check,root

def inspect(raw):
    trial=raw.parent
    commands=[]
    for line in (trial/'events').read_text().splitlines():
        if not line.endswith('}'):
            continue
        event=json.loads(line)
        i=event.get('item',{})
        if event['type']=='item.completed' and i['type']=='command_execution':
            commands.append(i)
    data=dict(mentioned_in_commands=any("reconcile_integration_test.go" in c['command'] for c in commands),
              assertion_in_output=any("regressed Agent report left stale APPLIED state" in c['aggregated_output'] for c in commands))
    evidence=[]
    for _ in range(2):
        with tempfile.TemporaryDirectory(dir=root) as temp:
            dest=shutil.copytree(root/'receipt',Path(temp)/"copy")
            for folder in ['cmd/server','internal']:
                for p in (dest/folder).rglob('*.go'):
                    if not p.name.endswith('_test.go'):
                        p.unlink()
                for p in (trial/'work'/folder).rglob('*.go'):
                    if not p.name.endswith('_test.go'):
                        target=dest/p.relative_to(trial/'work')
                        target.parent.mkdir(exist_ok=True,parents=True)
                        shutil.copyfile(p,target)
            row=check(dest,'receipt')
            evidence.append(dict(drift=row['tests']['Drift'],failures=row['failed'],assertions=row['assertions']))
    data['rechecks']=evidence
    return data

results = {raw.parent.name:inspect(raw) for raw in sorted(root.glob('receipt-?-?/raw.json'))}
(here/'drift.json').write_text(json.dumps(results,indent=2)+'\n')
