"""Recreate prepared inputs for offline inspection in an empty scratch copy."""
from pathlib import Path
import json,subprocess,sys,hashlib
load=lambda p:json.loads(Path(p).read_text())
d=Path.cwd()
archive=load('guides.json')
for variant in ['original','compact','inputs']:
    if (d/variant).exists():raise SystemExit('Use an empty scratch copy without '+variant)
for name,files in archive['index'].items():
    variant,t=name.split('/')
    sys.path.insert(0,str(d/'protocol'))
    from tasks import tasks
    skills={entry[0]:entry[1] for entry in tasks}
    dest=d/variant/('.' if t=='kit' else skills[t])
    for path,h in files.items():
        f=dest/path
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(archive['content'][h])
for name in ('files.json','controls.json','key.json','guides.json'):
    Path(name).rename(name+'.expected')
(d/'inputs').mkdir()
subprocess.run([sys.executable,'-B','protocol/prepare.py'],check=True)
for name in ('files.json','controls.json','key.json','guides.json'):
    assert load(name)==load(name+'.expected'),name
    Path(name+'.expected').replace(name)
for path,h in load('files.json').items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
print('Fixtures and integrity controls reproduced')
