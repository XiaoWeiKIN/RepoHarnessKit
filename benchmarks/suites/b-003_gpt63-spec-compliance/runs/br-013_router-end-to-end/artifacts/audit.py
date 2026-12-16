"""Validate portable evidence against the private session copies before sealing."""
from pathlib import Path
import re,hashlib,json,sys,tempfile,subprocess as sp,shutil
d=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(d/'protocol'))
from rules import active
from cases import groups
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
data=json.loads((d/'summary.json').read_text())
keys=json.loads((d/'key.json').read_text())
assert len(keys)==len(data['rows'])==len(set(keys.values()))
for line in (d/'checksums').read_text().splitlines():
    h,name=line.split()
    assert sha(d/name)==h
for row in data['rows']:
    i=row['id']
    p=d/i
    o=json.loads((d/'observations'/(i+'.json')).read_text())
    raw=json.loads((p/'raw.json').read_text())
    assert all(o[k]==v for k,v in raw.items())
    assert not (p/'home/.codex/auth.json').is_symlink()
    assert o['code']==0 and o['events_sha256']==sha(p/'events') and o['stderr_sha256']==sha(p/'stderr')
    assert o['trace']['hook']==(row['arm']!='A')
    assert o['trace']['visible']==row['visible']
    assert o['trace']['log_sha256']==sha(next((p/'home/.codex').glob('sessions/**/*.jsonl')))
    assert o['scope_ok']
    assert o['trace']['usage_sum']==[raw['usage'][x] for x in ('input_tokens','cached_input_tokens','output_tokens')]
    if row['arm']!='A':
        for name,digest in json.loads((d/'inventory.json').read_text())[row['arm']].items():
            assert sha(p/'work'/name)==digest
    assert row['first']+row['later']==row['tokens']
    files={f.name:sha(f) for f in (d/'blind'/keys[i]).iterdir()}
    assert all(sha(p/'work'/name)==h for name,h in files.items())
    if 'guide.md' in files:
        text=(p/'work'/'guide.md').read_text()
        if 'notes.md' in text:
            for rev in re.findall(r'(?<![a-zA-Z0-9])[0-9a-f]{7,40}(?![a-zA-Z0-9])',text):
                heads=[sp.check_output(['git','rev-parse',q],cwd=p/'work',text=True).strip() for q in ('HEAD','HEAD:notes.md','HEAD^{tree}')]
                if not any(h.startswith(rev) for h in heads):print('review reference',i,rev)
    patch=d/'patches'/(i+'.diff')
    assert sha(patch)==o['patch_sha256']
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        root=shutil.copytree(d/'seeds'/row['task'],Path(tmp)/'copy')
        sp.run(['git','apply',str(patch)],cwd=root,check=True)
        assert {f.name:sha(f) for f in root.iterdir() if f.suffix=='.go' or f.name=='guide.md'}==files
    assert row['scores'].keys()==active(row['task']).keys()
    assert row['tokens']==raw['usage']['input_tokens']+raw['usage']['output_tokens']-raw['usage']['cached_input_tokens']
assert len(data['rules'])==56 and len(data['specs'])==9
assert all(r['A']['n']==r['H']['n'] for r in data['rules'].values())
for a in 'ABH':
    assert sum(r[a]['p'] for r in data['rules'].values())==data['all'][a]['p']
    assert sum(r[a]['n'] for r in data['rules'].values())==data['all'][a]['n']
print('Verified',len(keys),'sessions')
