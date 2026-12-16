import json,sys,hashlib,zipfile,statistics
from pathlib import Path
d=Path(sys.argv[1]).resolve()
def load(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
data=load(d/'summary.json')
audit=load(d/'audit.json')
summary={}
for a in 'ABH':
    rows=[load(p) for p in sorted((d/'observations').glob('*.json')) if load(p)['arm']==a]
    assert len(rows)==12
    grid=[load(d/'grid'/(r['id']+'.json')) for r in rows]
    net=[r['usage']['input_tokens']-r['usage']['cached_input_tokens']+r['usage']['output_tokens'] for r in rows]
    assert sum(net)==data['totals'][a]['tokens']
    assert sum(len(r['misses']) for r in rows)==data['totals'][a]['miss']
    assert all(len(r['hidden']['checks'])==5 and r['models']==['gpt-6.3-astra'] and r['unit']['exit']==0 and r['test_changed'] and r['in_scope'] for r in rows)
    assert len(grid)==12
    summary[a]=dict(grid_total=sum(g['n'] for g in grid),grid_fails=sum(len(g['failed']) for g in grid),grid_clean=sum(not g['failed'] for g in grid),
        green_but_missed=[g['id'] for g,r in zip(grid,rows) if g['failed'] and r['strict']],
        cost_median=statistics.median(net),uncached_input=sum(r['usage']['input_tokens']-r['usage']['cached_input_tokens'] for r in rows),
        setup=sum(r['setup_s'] for r in rows))
assert len(list((d/'grid').glob('*.json')))==48
assert all(not load(p)['failed'] for p in (d/'grid').glob('*.json') if not p.stem.startswith('job'))
for j in (d/'observations').glob('*.json'):
    assert sha(d/'patches'/(j.stem+'.diff'))==load(j)['patch_sha256']
    assert audit['rows'][j.stem]['valid']==load(d/'replays'/j.name)['valid']
for c in ['HA','HB','BA']:
    b,a=c
    pairs=data['records']
    near={k:[r[a]['miss'],r[b]['miss']] for k,r in pairs.items() if .95<=r[b]['tokens']/r[a]['tokens']<=1.05}
    assert len(near)==data['contrasts'][c]['pairs_in_band']
    summary[c]=dict(inside=near,lower=sum(r[b]['tokens']<r[a]['tokens']*.95 for r in pairs.values()),higher=sum(r[b]['tokens']>r[a]['tokens']*1.05 for r in pairs.values()))
print(summary)
(d/'checks.json').write_text(json.dumps(summary,indent=2)+'\n')
