"""Post-hoc detector check on existing submissions. Never prompt an agent or change primary scores."""
import json
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from broker import verify
from retrieve import retrieve

root, prior, earlier_artifacts=map(Path,sys.argv[1:])
question=json.loads((here/'protocol/tasks.json').read_text())['receipt']
targets=retrieve(root/'seed',question)
out={}
import hashlib
for run, host, evidence in [('BR-006',prior,earlier_artifacts),('BR-007',root,here)]:
    for arm in (['A','B'] if run=='BR-006' else ['A','B','C']):
        key='receipt-1-'+arm
        work=host/key/'work'
        manifest=json.loads((evidence/'observations'/(key+'.json')).read_text())
        assert all(hashlib.sha256((work/p).read_bytes()).hexdigest()==h
                   for p,h in manifest['changes'].items() if h)
        record=verify(root,work,targets)
        print(run,key,record['ok'],flush=True)
        out[run+'_'+key]=record
(here/'replay.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
