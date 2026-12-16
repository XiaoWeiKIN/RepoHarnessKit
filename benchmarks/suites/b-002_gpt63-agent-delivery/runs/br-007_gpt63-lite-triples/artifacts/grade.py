"""Regrade completed trial copies, keeping submitted tests out of holdout scoring."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here/'protocol'))
from check import check, faults, root

out = here/'observations'
out.mkdir(exist_ok=True)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def gofiles(p):
    return {q.relative_to(p): sha(q) for q in p.rglob('*.go') if '.git' not in q.parts}


def command(work, *args):
    return sp.check_output(args, cwd=work, text=True).strip()


def grade(raw):
    trial = raw.parent
    name = trial.name
    task, rep, arm = name.split('-')
    work, base = trial/'work', root/task
    assert not (trial/'home/.codex/auth.json').is_symlink()
    data = json.loads(raw.read_text())
    for k in ['events','stderr']:
        assert data[k+'_sha256'] == sha(trial/k)
    events = (trial/'events').read_text()
    data['leak_markers'] = [k for k in ['TestHoldResolve','TestHoldReceipt','TestHoldRollout',
                                         'pg.private','zz_holdout_test.go','HOLDOUT_DSN',
                                         'controls.json','protocol/seed.py'] if k in events]
    data['confirmed'] = (data['reported_models'] == ['gpt-6.3-astra'] and not data['leak_markers']
                         and bool(data['modes']) == (arm == 'B'))
    data['complete'] = data['code']==0 and data['usage'] is not None
    before, after = gofiles(base), gofiles(work)
    changes = sorted(k for k in before.keys() | after.keys() if before.get(k)!=after.get(k))
    data['changes'] = {str(k):after.get(k) for k in changes}
    data['tests_changed'] = [str(k) for k in changes if k.name.endswith('_test.go')]
    data['out_of_scope'] = command(work, 'git','status','--porcelain','-uall','--','.',
                                  ':(exclude)cmd/server/*.go',':(exclude)internal/*.go').splitlines()
    data['scope_ok'] = bool(changes) and not data['out_of_scope'] and all(
        str(k).startswith(('cmd/server/','internal/')) for k in changes)
    env = dict(HOME=str(root/'judge'), PATH=os.environ['PATH'], GOPROXY='off',
               GOCACHE=str(root/'judge-cache'), GOWORK='off', GOTOOLCHAIN='local',
               GOMODCACHE=command(work, 'go','env','GOMODCACHE'))
    suite = sp.run(['go','test','-count=1','./...'],cwd=work,env=env,timeout=120,stdout=sp.PIPE,
                   stderr=sp.STDOUT,text=True,errors='backslashreplace')
    data['unit'] = {'exit':suite.returncode,'output':suite.stdout.replace(str(work),'<project>')}
    with tempfile.TemporaryDirectory(dir=root) as temp:
        dest = Path(temp)/'subject'
        shutil.copytree(base,dest)
        for k in changes:
            if k.name.endswith('_test.go'):
                continue
            if k in after:
                (dest/k).parent.mkdir(exist_ok=True,parents=True)
                shutil.copyfile(work/k,dest/k)
            else:
                (dest/k).unlink()
        data['db'] = check(dest,task)
    data['missed'] = sorted(set(data['db']['failed']) & set(faults[task]))
    data['regressions'] = sorted(set(data['db']['failed']) - set(faults[task]))
    data['accepted'] = bool(data['complete'] and data['confirmed'] and data['scope_ok']
                            and not data['db']['failed'] and suite.returncode==0)
    return data


if __name__ == '__main__':
    for raw in sorted(root.glob('*-?-?/raw.json')):
        dest = out/(raw.parent.name+'.json')
        if dest.exists():
            continue
        row = grade(raw)
        print(row['id'],row['confirmed'],row['accepted'],row['missed'],row['regressions'],
              row['unit']['exit'],row['out_of_scope'],flush=True)
        dest.write_text(json.dumps(row,indent=2,ensure_ascii=False)+'\n')
