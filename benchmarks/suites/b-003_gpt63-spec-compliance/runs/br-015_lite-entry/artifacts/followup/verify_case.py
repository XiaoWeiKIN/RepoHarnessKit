import json,os,sys,subprocess as sp,shutil,hashlib,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(root/'protocol'))
from probes import render
raw=json.loads((here/'extra/raw.json').read_text())
assert raw['code']==0 and raw['models']==['gpt-6.3-astra']
p=here/'extra/work'
assert not (here/'extra/home/.codex/auth.json').is_symlink()
assert (p/'AGENTS.md').read_bytes()==(root/'guidance/archive').read_bytes()
assert (p/'compat_test.go').read_bytes()==(here/'seeds/archive/compat_test.go').read_bytes()
assert not sp.check_output(['git','diff','HEAD','--','go.mod','compat_test.go','AGENTS.md','contract.md'],cwd=p)
sp.check_call(['git','add','-N','.'],cwd=p)
patch=sp.check_output(['git','diff','HEAD'],cwd=p)
(here/'extra.diff').write_bytes(patch)
env=dict(os.environ,GOWORK='off',GOCACHE=str(root/'judge-cache'),GOTOOLCHAIN='local',GOPROXY='off')
def check(path):
    r=sp.run(['go','test','-vet=all','-count=1','./...'],cwd=path,env=env,text=True,stdout=sp.PIPE,stderr=sp.STDOUT)
    print(r.returncode,r.stdout[:450])
    return dict(code=r.returncode,invalid_map_key='invalid map key type' in r.stdout)
out={'trial':raw,'changes':hashlib.sha256(patch).hexdigest()}
with tempfile.TemporaryDirectory() as tmp:
    for t,delta in [('seed',None),('initial',root/'patches/job05.diff'),('extra',here/'extra.diff')]:
        repo=shutil.copytree(here/'seeds/archive',Path(tmp)/t)
        if delta:sp.check_call(['git','apply',str(delta)],cwd=repo)
        out[t]=check(repo)
        if t=='extra':
            (repo/'extra_probe_test.go').write_text(render('archive',''))
            out['hidden']=check(repo)
(here/'results.json').write_text(json.dumps(out,indent=2)+'\n')
