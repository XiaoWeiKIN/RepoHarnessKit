"""Exploratory fault detection, frozen upstream mutations, excluding D's provided test."""
from grade import *
import ast
faults=ast.literal_eval(next(n.value for n in ast.parse((root/'protocol/mutants.py').read_text()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='faults'))
def replay_one(job):
    j,t,_,a=job
    _,pkg,filename,_,_=cases[t]
    r=json.loads((root/'observations'/(j+'.json')).read_text())
    with tempfile.TemporaryDirectory(dir=root/'tmp') as tmp:
        base=shutil.copytree(root/'seeds'/t,Path(tmp)/'base')
        check(base,'git','apply',str(root/'patches'/(j+'.diff')))
        for f in r['added_tests']:(base/f).unlink()
        path=base/pkg/'guard_test.go'
        path.write_text(render(t,True))
        example=test(base,pkg)['status'].get('TestRhkExample','unknown')
        source=shutil.copytree(root/'seeds'/t,Path(tmp)/'upstream')
        target=source/pkg/filename
        ref=(root/'refs'/t/filename).read_text()
        target.write_text(ref)
        files=r['added_tests']
        for f in files:check(source,'git','apply','--include='+f,str(root/'patches'/(j+'.diff')))
        def execute():
            z=test(source,None)
            return [z['exit'],[n for n,status in z['status'].items() if status=='fail']]
        good=execute()
        before,after=faults[t]
        target.write_text(ref.replace(before,after,1))
        bad=execute()
        detection='unverified' if good[0] or not files or (bad[0] and not bad[1]) else 'caught' if bad[0] else 'missed'
        print(j,t,a,example,detection,flush=True)
        return dict(example_on_candidate=example,agent_tests=detection,reference=good,mutant=bad)
jobs=json.loads((root/'jobs.json').read_text())
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    save(root/'replay_tests.json',dict(zip([j[0] for j in jobs],pool.map(replay_one,jobs))))
