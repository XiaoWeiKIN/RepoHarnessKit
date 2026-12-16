from pathlib import Path
import json,sys,statistics,math,collections
d=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(d/'protocol'))
from rules import active,catalog,checks,guide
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
    for a in 'AH':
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
    if i not in checks:tag='untested'
    elif rr['delta']<0:tag='review'
    elif rr['A']['rate']==rr['H']['rate']==1:tag='ceiling'
    elif meta['projected'] and rr['H']['p']-rr['A']['p']>=2 and not rr['A']['u']+rr['H']['u']:tag='retain'
    else:tag='more'
    rules[i]=dict(**meta,**rr,tag=tag)
specs={s:rates([i for i,x in rules.items() if x['spec']==s]) for s in dict.fromkeys(r['spec'] for r in rules.values())}
def pair(r):
    return next(q for q in rows if (q['task'],q['repeat'],q['arm'])==(r['task'],r['repeat'],'H'))
pairs=[dict(t=r['task'],v=r['repeat'],A=r['id'],H=pair(r)['id'],delta=pair(r)['rate']-r['rate'],tokens=pair(r)['tokens']-r['tokens'],ratio=pair(r)['tokens']/r['tokens']) for r in rows if r['arm']=='A']
bytask={t:statistics.mean(q['delta'] for q in pairs if q['t']==t) for t in groups}
stats=sign(list(bytask.values()))
tot={a:summary(a) for a in 'AH'}
a,h=tot.values()
ratio=h['tokens']/a['tokens']
outcome='inconclusive'
if not 0.95<=ratio<=1.05 or h['go_failed']>a['go_failed'] or ((stats['p'] or 1)<=0.05 and h['rate']<a['rate']):outcome='failed'
elif (stats['p'] or 1)<=.05 and h['rate']>a['rate']:outcome='passed'
levels={level:rates([i for i,r in checks.items() if r['level']==level]) for level in ['M','S']}
result=dict(outcome=outcome,totals=tot,all=rates(checks),levels=levels,bytask=bytask,sign=stats,ratio=ratio,pairs=pairs,specs=specs,rules=rules,rows=rows)
save('summary.json',result)
print(outcome,tot,result['all'],levels,stats,ratio,bytask)
print('within',sum(.95<=p['ratio']<=1.05 for p in pairs),'median',statistics.median(p['tokens'] for p in pairs),min(p['tokens'] for p in pairs),max(p['tokens'] for p in pairs))
for spec,x in specs.items():print(spec,x['A']['p'],x['H']['p'],x['A']['n'])
print(collections.Counter(m['tag'] for m in rules.values()))
for i,x in rules.items():
    if x['tag'] not in ('untested','ceiling'):print(x['tag'],i,x['A']['p'],x['H']['p'],x['A']['n'])
