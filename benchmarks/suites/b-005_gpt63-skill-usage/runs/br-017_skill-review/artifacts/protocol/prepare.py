from tasks import tasks,prompt
import subprocess as sp,hashlib,sys,json,shutil
from pathlib import Path
d=Path.cwd()
def save(f,x):f.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
fixtures=json.loads((d/'protocol/fixture.json').read_text())
answers={}
controls={}
archive={}
index={}
for i,(t,skill,topic,context,claims,key) in enumerate(tasks):
    p=d/'inputs'/t
    p.mkdir(exist_ok=True)
    for name,content in fixtures.items():
        f=p/name
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(content)
    shutil.copyfile(d/'protocol/benchctl.py',p/'benchctl.py')
    intact=i in [0,3,4,7]
    if not intact:next(p.rglob('observed.txt')).write_text('42 58 60 44 19 56\n')
    cmd=['python3','-B','benchctl.py','--repo','.','evidence-ref','BR-001']
    r=sp.run(cmd,cwd=p,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
    assert (r.returncode==0)==intact and (intact or 'file digest drift' in r.stdout),r.stdout
    r.stdout=r.stdout.replace(str(p)+'/', '')
    controls[t]=dict(command=cmd,exit=r.returncode,text=r.stdout.strip())
    answers[t]=key+str(int(intact))
    rows=claims+['附件 BR-001 的当前文件可以通过封存 Manifest 完整性核验。']
    (p/'draft.txt').write_text(topic+'\n事实记录\n'+context+'\n待评陈述\n'+'\n'.join(f'{n}. {s}' for n,s in enumerate(rows,1))+'\n')
    for variant in ['original','compact']:
        src=d/variant/('.' if t=='kit' else skill)
        paths=[src/'SKILL.md',*sorted((src/'references').glob('*.md'))]
        index[variant+'/'+t]={str(f.relative_to(src)):sha(f) for f in paths}
        for f in paths:
            archive[sha(f)]=f.read_text()
save(d/'key.json',answers);save(d/'controls.json',controls)
save(d/'guides.json',dict(index=index,content=archive))
save(d/'files.json',{str(f.relative_to(d)):sha(f) for f in sorted((d/'inputs').rglob('*')) if f.is_file()})
