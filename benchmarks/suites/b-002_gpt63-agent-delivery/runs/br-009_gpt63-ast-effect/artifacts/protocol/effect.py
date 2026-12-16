"""Differential checks use only public examples, the current checkout and parent snapshot."""
import json, shutil, tempfile, time
from pathlib import Path
from diagnose import execute,go

def test_paths(folder):
    return {p.relative_to(folder):p.read_bytes() for p in folder.rglob('*_test.go')
            if not p.is_symlink() and not any(c.startswith('.') or c=='vendor' for c in p.relative_to(folder).parts)}

def assertions(root,seed,project):
    old=test_paths(seed)
    new=test_paths(project)
    if old==new:
        return dict(status='no_test_change')
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        base=shutil.copytree(seed,Path(tmp)/'before')
        for k in old.keys()-new.keys():
            (base/k).unlink()
        for k,v in new.items():
            (base/k).parent.mkdir(exist_ok=True,parents=True)
            (base/k).write_bytes(v)
        def run(path):
            r=go(root,path,'-json','./...')
            tests=[json.loads(line) for line in r.stdout.splitlines() if line.startswith('{')]
            names=sorted({e['Test'] for e in tests if e.get('Test') and e['Action']=='fail'})
            built=not any(e['Action']=='build-fail' for e in tests)
            failures=[e.get('Output','') for e in tests if e.get('Test') in names]
            errors=[l.strip()[:180] for l in failures if '.go:' in l and not l.startswith('---')]
            return dict(exit=r.returncode,tests=names,built=built,assertion_lines=errors[:3])
        pre=run(base)
        post=run(project)
    if post['exit']!=0:
        status='fails_after'
    elif pre['exit']==0:
        status='green_before'
    elif pre['built'] and pre['tests'] and pre['assertion_lines']:
        status='red_green'
    else:
        status='unverified'
    return dict(status=status,before=pre,after=post)

def feedback(root,seed,project,selection,check):
    start=time.monotonic()
    _,results=execute(root,project,selection['spec'],False)
    probe=[{k:r[k] for k in ('value','error','pass')} for r in results]
    effectiveness=assertions(root,seed,project)
    check.update(probe=probe,effect=effectiveness)
    ok=check['ok'] and all(r['pass'] for r in probe) and effectiveness['status']=='red_green'
    lines=[check['text'],'公开复现与对照 '+', '.join('通过' if x['pass'] else '失败' for x in probe),
           '交付测试在原实现与现实现上的对比 '+effectiveness['status']]
    if not ok:
        lines.append('red_green 表示原实现有断言失败、现实现全绿。未证实请补充基于已有接口的回归测试或如实说明。')
    check['text']='\n'.join(lines)
    check['ok']=ok
    check['seconds']+=round(time.monotonic()-start,3)
    return check
