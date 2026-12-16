"""Reconstruct every patch and independently check the private run evidence before sealing."""
from grade import *
def audit(job):
    ident,t,v,a=job
    p=root/ident
    w=p/'work'
    r=json.loads((root/'observations'/(ident+'.json')).read_text())
    assert all(r[k]==val for k,val in json.loads((p/'raw.json').read_text()).items())
    assert r['trace']==inspect(p,r)
    assert not (p/'home/.codex/auth.json').is_symlink()
    assert r['events_sha256']==sha(p/'events') and r['stderr_sha256']==sha(p/'stderr')
    assert r['scope_ok'] and r['patch_sha256']==sha(root/'patches'/(ident+'.diff'))
    with tempfile.TemporaryDirectory(dir=root/'tmp') as tmp:
        base=shutil.copytree(root/'seeds'/t,Path(tmp)/'copy')
        if a=='D':
            shutil.copyfile(root/'examples'/(t+'.txt'),base/cases[t][1]/'contract_example_test.go')
        if a!='A':shutil.copyfile(root/('lite.txt' if a=='B' else 'project.txt'),base/'AGENTS.md')
        check(base,'git','apply',str(root/'patches'/(ident+'.diff')))
        for f in base.rglob('*'):
            if f.is_file():assert sha(f)==sha(w/f.relative_to(base)),f
        assert all((base/f).exists() for f in r['changed'])
        for k,val in r['scores'].items():
            assert val==(r['isolated'].get(k,r['hidden'])['status'].get('TestRhk'+k)=='pass')
        assert not r['suite']['exit'] or r['suite']['diagnostic']
        assert r['trace']['visible']=={'A':[],'B':['lite'],'C':['project'],'D':['project']}[a]
for j in json.loads((root/'jobs.json').read_text()):audit(j)
print('Verified raw evidence and replayed patches')
