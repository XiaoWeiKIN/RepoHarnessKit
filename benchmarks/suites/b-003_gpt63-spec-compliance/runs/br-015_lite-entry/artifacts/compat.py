"""Exploratory downstream client compile check, excluded from BR-015 scoring."""
from pathlib import Path
import tempfile,json,os,shutil,subprocess as sp
d=Path.cwd()
rows={}
with tempfile.TemporaryDirectory() as tmp:
    for ident,t,version,arm in json.loads((d/'jobs.json').read_text()):
        if t not in ('archive','lookup'):continue
        for name in [t,ident]:
            if name in rows:continue
            p=shutil.copytree(d/'seeds'/t,Path(tmp)/name)
            if name==ident:
                sp.run(['git','apply',str(d/'patches'/(ident+'.diff'))],cwd=p,check=True)
            (p/'compare_test.go').write_text(f'package {t}_test\nimport api "example.org/{t}"\nvar _ map[api.Client]int\n')
            r=sp.run(['go','test','-run','^$','-vet=off','.'],cwd=p,text=True,stdout=sp.PIPE,stderr=sp.STDOUT,env=dict(os.environ,GOPROXY='off',GOWORK='off',GOTOOLCHAIN='local'))
            result='pass' if not r.returncode else 'not comparable' if 'invalid map key type' in r.stdout else 'unverified'
            rows[name]=result
            print(name,result,r.stdout[:180] if r.returncode else '')
(d/'compat.json').write_text(json.dumps(rows,indent=2)+'\n')
