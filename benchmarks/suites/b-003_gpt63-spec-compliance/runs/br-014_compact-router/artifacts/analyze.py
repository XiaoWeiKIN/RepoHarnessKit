from pathlib import Path
import json,sys,statistics,math,collections
d=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(d/'protocol'))
from rules import active,catalog,checks
from cases import groups
def load(name):return json.loads((d/name).read_text())
def save(name,row):(d/name).write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n')
manual={k:(set(flags.split(',')) if flags!='-' else set(),note) for k,flags,note in [line.split('\t') for line in (d/'reviews.tsv').read_text().splitlines()]}
keys=load('key.json')
adapters=load('adapters.json')
def score(r):
    k=keys[r['id']]
    neg,note=manual[k]
    t=r['task']
    trace=r['trace']
    mapping=active(t)
    assert neg<={item['probe'] for item in mapping.values()},(neg,t)
    out={}
    if groups[t]!='report':
        h=adapters.get(r['id'],r['hidden'])
        assert not h['build_failure'],r['id']
        for name,v in h['tests'].items():out[name[4:]]=v=='pass'
        m={key:row['detected'] for key,row in r['mutations'].items()}
        out.update(read=trace['read'],format=r['formatted'])
        out['suite']=all([trace['analysis'],trace['tests'],r['formatted'],r['unit']['exit']==0,m.get('effects' if groups[t]=='boundary' else 'identity')])
        if groups[t]=='boundary':out['surface']=m['surface']
        else:
            out['opttests']=m['validation'] and 'opttests' not in neg
            out['factorytests']=m['absence'] and m['identity']
            out['Apply']=out['Apply'] and 'Apply' not in neg
    for item in mapping.values():
        p=item['probe']
        if p not in out:
            assert p in 'units abstraction flow stage scope name stutter ownership delegate state evidence procedure term fresh authority provenance equivalent target diagnose change verify'.split(),p
            out[p]=p not in neg
    return {i:out[x['probe']] for i,x in mapping.items()}
rows=[]
for ident,t,v,arm in load('jobs.json'):
    r=load('observations/'+ident+'.json')
    s=score(r)
    u=r['usage']
    m=r.get('mutations',{})
    rows.append(dict(id=ident,key=keys[ident],task=t,arm=arm,repeat=v,scores=s,rate=sum(x is True for x in s.values())/len(s),
        tokens=u['input_tokens']-u['cached_input_tokens']+u['output_tokens'],input=u['input_tokens'],cached=u['cached_input_tokens'],output=u['output_tokens'],
        gross=u['input_tokens']+u['output_tokens'],seconds=r['elapsed'],mutants=len(m),detected=sum(x['detected']==True for x in m.values()),
        unverified=sum(x['detected']==None for x in m.values()),go_failed=int(r.get('unit',{}).get('exit',0)!=0)))
def rates(ids):
    result={}
    for a in 'ABH':
        verdicts=[v for r in rows if r['arm']==a for i,v in r['scores'].items() if i in ids]
        n=len(verdicts)
        p=verdicts.count(True)
        u=verdicts.count(None)
        result[a]=dict(p=p,n=n,u=u,rate=p/n if n else None,known=p/(n-u) if n>u else None)
    if result['A']['n']: result['delta']=result['H']['rate']-result['A']['rate']
    return result
def summary(a):
    x=[r for r in rows if r['arm']==a]
    return dict(rate=statistics.mean(q['rate'] for q in x),**{k:round(sum(q[k] for q in x),3) for k in 'tokens input cached output gross seconds mutants detected unverified go_failed'.split()})
def sign(diffs):
    n=sum(abs(x)>1e-10 for x in diffs)
    pos=sum(x>1e-10 for x in diffs)
    p=min(1,2*sum(math.comb(n,i) for i in range(1+min(pos,n-pos)))/2**n) if n else None
    return dict(up=pos,down=n-pos,ties=len(diffs)-n,p=p)
rules={}
for i,meta in catalog.items():
    rr=rates([i])
    meta=dict(meta,**checks.get(i,{}))
    rules[i]=dict(**meta,**rr)
specs={s:rates([i for i,x in rules.items() if x['spec']==s]) for s in dict.fromkeys(r['spec'] for r in rules.values())}
diag=load('diagnostics.json')
assert len(diag)==len(rows)==18
tot={a:summary(a) for a in 'ABH'}
for r in rows:
    o=load('observations/'+r['id']+'.json')
    z=diag[r['id']]
    assert o['scope_ok'] and o['code']==0 and o['models']==['gpt-6.3-astra']
    r.update({k:z[k] for k in ['first','later','router_count','card_count','router_bytes','activation_bytes','budget_errors','retries','rehydrate_count','responses']})
    r.update({k:o['trace'][k] for k in ['view','hook','visible','delivered','mode','activation','analysis','tests']})
    r['commands']=o['commands']
    r['resolved']=len(o['trace']['resolved'])
    assert r['tokens']==r['first']+r['later']
for a in tot:
    ran=[r for r in rows if r['arm']==a]
    tot[a].update({k:sum(r[k] for r in ran) for k in ['commands','first','later','router_count','card_count','router_bytes','activation_bytes','budget_errors','retries','rehydrate_count','hook','visible','delivered','analysis','tests','responses']})
    tot[a]['perfect']=sum(r['rate']==1 for r in ran)
    tot[a]['modes']=dict(collections.Counter(r['mode'] or 'native' for r in ran))
def describe(ds):
    return dict(median=statistics.median(ds),lo=min(ds),hi=max(ds),**sign(ds))
bytask={t:{r['arm']:r for r in rows if r['task']==t} for t in groups}
assert all(set(x)==set('ABH') for x in bytask.values())
def compare(arm,ref):
    dst={}
    for k in ['rate','tokens','first','later','gross','seconds','commands']:
        ds=[round(x[arm][k]-x[ref][k],8) for x in bytask.values()]
        dst[k]=dict(**describe(ds),total_ratio=tot[arm][k]/tot[ref][k])
    dst['inside']=sum(.95<=x[arm]['tokens']/x[ref]['tokens']<=1.05 for x in bytask.values())
    dst['omit_one']={t:(tot[arm]['tokens']-x[arm]['tokens'])/(tot[ref]['tokens']-x[ref]['tokens']) for t,x in bytask.items()}
    return dst
contrast={pair:compare(*pair) for pair in ['HA','HB','BA']}
a,b,h=tot['A'],tot['B'],tot['H']
ratio=h['tokens']/a['tokens']
delivery=load('delivery.json')
for akey in 'BH':
    totals=tot[akey]
    cases=[delivery[r['id']] for r in rows if r['arm']==akey]
    for field in ('combined','exact','preflight','brief_activate','brief_evidence','raw'):
        totals[field]=sum(x[field] for x in cases)
outcome='inconclusive'
sig=(contrast['HB']['tokens']['p'] or 1)<=.05
incomplete=any(not delivery[r['id']]['exact'] or not delivery[r['id']]['preflight'] or not delivery[r['id']]['combined'] for r in rows if r['arm']=='H' and r['mode']=='governed')
if incomplete or h['rate']<b['rate'] or h['go_failed']>b['go_failed'] or (sig and h['tokens']>b['tokens']):outcome='failed'
elif sig and h['tokens']<b['tokens']:outcome='passed'
levels={level:rates([i for i,r in checks.items() if r['level']==level]) for level in ['M','S']}
result=dict(outcome=outcome,native_budget=.95<=ratio<=1.05,totals=tot,all=rates(checks),levels=levels,contrast=contrast,ratio=ratio,specs=specs,rules=rules,rows=rows)
save('summary.json',result)
print(outcome,tot,result['all'],levels,ratio)
for t,x in bytask.items():
    print(t,[(a,sum(x[a]['scores'].values()),len(x[a]['scores']),x[a]['tokens'],x[a]['seconds']) for a in 'ABH'])
for i,x in rules.items():
    if x['A']['n'] and any(x[a]['rate']!=1 for a in 'ABH'):print(i,x['A']['p'],x['B']['p'],x['H']['p'],x['A']['n'])
