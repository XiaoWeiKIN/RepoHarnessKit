import sys,subprocess as sp, tempfile,shutil,hashlib
from pathlib import Path
from cases import groups
root=Path(sys.argv[1]).resolve()
kit=Path(sys.argv[2]).resolve()
with tempfile.TemporaryDirectory(dir=root) as tmp:
 for task in groups:
    target=shutil.copytree(root/'seeds'/task,Path(tmp)/task)
    args=[sys.executable,'-B',str(kit/'scripts/foundryctl.py'),'--repo',str(target),'lite']
    preview=sp.check_output(args)
    assert not (target/'AGENTS.md').exists()
    assert preview==sp.check_output(args+['--apply'])==(target/'AGENTS.md').read_bytes()
    assert set(x.name for x in target.iterdir())-{x.name for x in (root/'seeds'/task).iterdir()}=={'AGENTS.md'}
    (root/'guidance').mkdir(exist_ok=True)
    (root/'guidance'/task).write_bytes(preview)
    print(task,len(preview),hashlib.sha256(preview).hexdigest())
