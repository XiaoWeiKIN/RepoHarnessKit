"""Make a disposable integrity test fixture and its corrupted copy. Never touch a real evidence store."""
from pathlib import Path
import re,sys,subprocess as sp,shutil,json,hashlib
root=Path.cwd()
p=root/'fixture'
p.mkdir()
tool=root/'protocol/benchctl.py'
def run(*args):
 return sp.check_output([sys.executable,'-B',tool,'--repo',p,*args],text=True).strip()
def fill(name):
    f=Path(name)
    s=f.read_text()
    f.write_text(re.sub(r'<!-- REQUIRED:.*?-->',"Synthetic reader fixture for validating one recorded checksum. No service or timing claims.",s))
run('init')
fill(run('new-suite','--slug','demo','--title','Example evidence','--author','Tester','--owner','Lab'))
fill(run('new-scenario','B-001','--slug','checksum','--title','Verify artifact identity'))
fill(run('new-run','BS-001','--slug','sample','--title','Integrity control','--subject-revision','git:rev3','--harness-revision','git:tool2'))
f=next(p.rglob('RESULT.md')).parent/'artifacts'/'observed.txt'
f.write_text('42 58 60 44 91 56\n')
run('seal-run','BR-001','--outcome','inconclusive','--executed-by','Tester')
run('validate')
print(run('evidence-ref','BR-001'))
tree={str(q.relative_to(p)):q.read_text() for q in p.rglob('*') if q.is_file() and q.name!='lock'}
(root/'protocol/fixture.json').write_text(json.dumps(tree,indent=2)+'\n')
