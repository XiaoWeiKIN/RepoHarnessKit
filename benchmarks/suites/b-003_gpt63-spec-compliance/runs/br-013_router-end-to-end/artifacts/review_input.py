"""Generate arm-free views in randomized order. Keep key separate."""
import json,sys,random,re,hashlib
from pathlib import Path
d=Path(sys.argv[1])
key=d/'key.json'
if not key.exists():
    ids=[j[0] for j in json.loads((d/'jobs.json').read_text())]
    random.SystemRandom().shuffle(ids)
    key.write_text(json.dumps({j:chr(65+i) for i,j in enumerate(ids)},indent=2))
index=json.loads(key.read_text())
for i,k in index.items():
    if not (d/'observations'/(i+'.json')).exists():continue
    w=d/i/'work'
    output=d/'blind'/k
    if output.exists():continue
    output.mkdir()
    for f in w.iterdir():
        if f.name=='guide.md' or f.suffix=='.go':(output/f.name).write_text(f.read_text())
