"""Copy installed workflow files from vetted, offline test projects. No product code or .git metadata."""
import hashlib,json,sys,shutil
from pathlib import Path
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory(tree):
    return {str(p.relative_to(tree)):sha(p) for p in sorted(tree.rglob('*')) if p.is_file()}
hook='.codex/hooks.json'
router='.repo-foundry/engineering-specs/spec_router.py'
adapter='.agents/skills/engineering-specs/scripts/spec_router.py'
manifest='docs/.engineering/harness.json'
def prepare(d,projects):
    records={}
    for a,project in zip('BH',projects):
        dest=d/'assets'/a
        for name in ['.agents','.codex','.repo-foundry','.claude','docs','ARCHITECTURE.md','AGENTS.md']:
            p=project/name
            assert not p.is_symlink()
            if p.is_file():
                shutil.copyfile(p,dest/name)
            else:
                assert not any(f.is_symlink() for f in p.rglob('*'))
                shutil.copytree(p,dest/name,ignore=shutil.ignore_patterns('lock','__pycache__'))
        records[a]=inventory(dest)
        assert records[a][hook]=='0ec638347f8849879b80e95c8cb985ee73cd9ec1aab82282cf0f1f0cce424e20'
        assert records[a][adapter]=='ffa85acde47f8efa4b61b65ecbff760dbb3f70ad5d8efb9a5c7f387b7d9c6766'
        assert records[a][router]==dict(B='de6c4c3dc805bbabeeb2b457235cf54344dc10e917a759dd49612c0f70f5f433',H='4f8cc1f41ce37255a8c6544303748b908a63b2b8c990d794862117b686ffb749')[a]
        assert json.loads((dest/manifest).read_text())['governance']['profile']=='adaptive'
    assert records['B'].keys()==records['H'].keys()
    assert {p for p in records['B'] if records['B'][p]!=records['H'][p]}=={router,manifest,'.agents/skills/engineering-specs/SKILL.md'}
    (d/'inventory.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':
    prepare(Path(sys.argv[1]),map(Path,sys.argv[2:]))
