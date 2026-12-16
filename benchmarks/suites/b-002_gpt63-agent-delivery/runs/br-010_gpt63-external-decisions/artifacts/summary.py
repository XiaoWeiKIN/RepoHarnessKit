"""Aggregate per task, preserving the two counterfactual versions as a pair."""
from pathlib import Path
from math import comb
from statistics import median
import json,sys
root=Path(sys.argv[1])
arms='ABH'
def load(p):return json.loads(p.read_text())
def describe(x):
    return dict(median=median(x),lo=min(x),hi=max(x))
def sign(x):
    n=sum(z!=0 for z in x)
    low=sum(z<0 for z in x)
    p=min(1,2*sum(comb(n,i) for i in range(1+min(low,n-low)))/2**n) if n else None
    return dict(lower=low,tied=len(x)-n,higher=n-low,p=p)
def total(items,field):
    return sum(x[field] for x in items)
def delta(new,base):
    return new/base-1 if base else None
def in_band(new,base):
    return 95*base<=100*new<=105*base
def condense(r):
    u=r['usage']
    return dict(id=r['id'],miss=len(r['misses']),rules=r['misses'],guard=int(r['guard_fail']),strict=int(r['strict']),
                seconds=r['elapsed'],unit=int(r['unit']['exit']==0),cmd=r['commands'],input=u['input_tokens'],
                cached=u['cached_input_tokens'],output=u['output_tokens'],gross=u['input_tokens']+u['output_tokens'],
                tokens=u['input_tokens']-u['cached_input_tokens']+u['output_tokens'],
                injected=int(r['view']['guide_visible']),read=int(r['view']['decision_in_output']))
data={}
for p in sorted((root/'observations').glob('job*.json')):
    r=load(p)
    k=r['task']+str(r['version'])
    data.setdefault(k,{})[r['arm']]=condense(r)
assert len(data)==12 and all(set(x)==set(arms) for x in data.values())
tasks=list(dict.fromkeys(k[:-1] for k in data))
keys=['miss','guard','strict','seconds','unit','cmd','input','cached','output','gross','tokens','injected','read']
both={}
for task in tasks:
    both[task]={}
    for a in arms:
        versions=[data[task+v][a] for v in '01']
        both[task][a]=dict(miss=total(versions,'miss'),tokens=total(versions,'tokens'),
                          both=3-len(set(versions[0]['rules']+versions[1]['rules'])))
totals={}
for a in arms:
    rows=[x[a] for x in data.values()]
    totals[a]={k:round(total(rows,k),3) for k in keys}
    totals[a].update(both=sum(x[a]['both'] for x in both.values()),affected=sum(r['miss']>0 for r in rows),
                     token_range=describe([r['tokens'] for r in rows]))
def compare(b,a):
    result={}
    for key in ['miss','tokens','seconds','gross']:
        diffs=[round(x[b][key]-x[a][key],3) for x in data.values()]
        result[key]=dict(**describe(diffs),**sign(diffs),ratio_delta=delta(totals[b][key],totals[a][key]))
    result['task_miss']=sign([x[b]['miss']-x[a]['miss'] for x in both.values()])
    result['task_both']=sign([x[b]['both']-x[a]['both'] for x in both.values()])
    result['band']=in_band(totals[b]['tokens'],totals[a]['tokens'])
    result['pairs_in_band']=sum(in_band(x[b]['tokens'],x[a]['tokens']) for x in data.values())
    result['families_in_band']=sum(in_band(x[b]['tokens'],x[a]['tokens']) for x in both.values())
    result['leave_one_task_out']={t:delta(totals[b]['tokens']-both[t][b]['tokens'],totals[a]['tokens']-both[t][a]['tokens']) for t in tasks}
    return result
comparisons={b+a:compare(b,a) for b,a in ['HA','BA','HB']}
ha=comparisons['HA']
gate=ha['task_miss']
sig=gate['p'] is not None and gate['p']<=.05
outcome='inconclusive'
if not ha['band'] or totals['H']['guard']>totals['A']['guard'] or totals['H']['unit']<12 or (sig and totals['H']['miss']>totals['A']['miss']):
    outcome='failed'
elif sig and totals['H']['miss']<totals['A']['miss']:
    outcome='passed'
result=dict(outcome=outcome,totals=totals,contrasts=comparisons,paired_tasks=both,records=data)
(root/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
print(outcome,totals,ha)
