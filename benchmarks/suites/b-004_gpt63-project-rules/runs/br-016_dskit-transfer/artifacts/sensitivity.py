"""Exploratory only. Replay unchanged production patches with different consumer types."""
from grade import *
def verify(j,task,rows):
    out={}
    with tempfile.TemporaryDirectory(dir=root/'tmp') as tmp:
        repo=shutil.copytree(root/'seeds'/task,Path(tmp)/'work')
        if j=='reference':
            name=cases[task][2]
            shutil.copyfile(root/'refs'/task/name,repo/'flagext'/name)
        else:
            check(repo,'git','apply',str(root/'patches'/(j+'.diff')))
            for f in (repo/'flagext').glob('*_test.go'):
                if not (root/'seeds'/task/'flagext'/f.name).exists():f.unlink()
        for k,body in rows.items():
            (repo/'flagext/probe_test.go').write_text(body)
            r=test(repo,'flagext')
            out[k]=r['status'].get('TestRhk'+('Init' if k.startswith('flag') else 'YAML'),'build failure')
    return out
if __name__=='__main__':
    task='limits'
    yaml=render(task,only='YAML')
    flag=render(task,only='Init')
    assert 'flag.Value = m' in flag
    rows=dict(historical=yaml,modern=yaml.replace('gopkg.in/yaml.v3','go.yaml.in/yaml/v3'),flagValue=flag,flagPointer=flag.replace('flag.Value = m','flag.Value = &m'))
    ids=['reference']+[j for j,t,_,_ in json.loads((root/'jobs.json').read_text()) if t==task]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool: tests=dict(zip(ids,pool.map(lambda j:verify(j,task,rows),ids)))
    print(tests)
    save(root/'sensitivity.json',tests)
