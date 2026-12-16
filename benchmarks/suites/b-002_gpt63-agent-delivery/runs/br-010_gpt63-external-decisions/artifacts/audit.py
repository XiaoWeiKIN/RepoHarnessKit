"""Verify isolation, visibility, cost records, public guards and patch reproducibility."""
import json,hashlib,sys,subprocess as sp,zipfile,tempfile,shutil
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from cases import cases,prompt
from select_rule import guide
d=Path(sys.argv[1]).resolve()
vis=Path(sys.argv[2]).resolve()
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def load(p):
    return json.loads(p.read_text())
def run(cwd,*args):
    return sp.check_output(args,cwd=cwd,text=True).strip()
def inventory(p):
    return {str(f.relative_to(p)):sha(f) for f in p.rglob('*') if f.is_file() and '.git' not in f.parts}
def digest(rows):return hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()
def signatures(p):
    return digest(inventory(p))
assert sha(d/'checksums')=='4179c69142824016aaefa66b433d42e89a4d5ac026e41428605091eb212fa2f3'
for line in (d/'checksums').read_text().splitlines():
    h,name=line.split()
    assert sha(d/name)==h
jobs=load(d/'jobs.json')
assert len(jobs)==36
by_arm={a:dict(visible=0,bind_error=0,green=0,detected=0,exposed_misses=0,unexposed_misses=0) for a in 'ABH'}
trees=defaultdict(set)
native=defaultdict(set)
rows={}
with zipfile.ZipFile(vis/'gpt63-decisions-diffs.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for ident,t,v,a in jobs:
        r=load(d/'observations'/(ident+'.json'))
        trial=d/ident
        raw=load(trial/'raw.json')
        assert all(r[key]==val for key,val in raw.items() if key!='view')
        trees[t].add(r['code_tree'])
        if a=='A':native[t].add(r['tree'])
        assert not (trial/'home/.codex/auth.json').is_symlink()
        assert r['stderr_sha256']==sha(trial/'stderr')
        patch=d/'patches'/(ident+'.diff')
        assert sha(patch)==r['patch_sha256']
        z.write(patch,patch.name)
        work=trial/'work'
        with tempfile.TemporaryDirectory(dir=d) as tmp:
            folder=Path(tmp)
            target=shutil.copytree(d/'scaffolds'/t,folder/'internal/report')
            sp.check_call(['git','apply',str(patch)],cwd=folder)
            assert inventory(target)==inventory(work/'internal/report')
        stream=(trial/'events').read_text()
        bind='bind: operation not permitted' in stream
        assert not any(k in stream for k in ['hidden_test.go','protocol/cases.py','protocol/control.py','/scaffolds/','/ops0.json','/ops1.json'])
        seen=r['view']['guide_visible'] or r['view']['decision_in_output']
        rep=load(d/'replays'/(ident+'.json'))
        s=by_arm[a]
        s['visible']+=seen
        s['bind_error']+=bind
        s['green']+=rep['valid']
        s['detected']+=len(rep['detected'])
        s['exposed_misses' if seen else 'unexposed_misses']+=len(r['misses'])
        rows[ident]=dict(bind=bind,visible=seen,valid=rep['valid'],detected=rep['detected'])
assert len(trees)==6 and all(len(x)==1 for x in list(trees.values())+list(native.values()))
assert set(native)==set(cases)
for t in cases:
    for v in (0,1):
        assert cases[t][7][v] in guide(d/f'ops{v}.json',prompt(t))
with zipfile.ZipFile(vis/'gpt63-decisions-diffs.zip') as z:
    assert len(z.namelist())==36 and z.testzip() is None
result=dict(arms=by_arm,rows=rows,tree_by_task={k:list(v)[0] for k,v in trees.items()},seed_digest=signatures(d/'seed'),patches_sha256=sha(vis/'gpt63-decisions-diffs.zip'))
(d/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(by_arm)
