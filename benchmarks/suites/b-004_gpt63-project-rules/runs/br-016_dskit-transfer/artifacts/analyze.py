from pathlib import Path
import json,hashlib,math,statistics as st,csv
def read(name):return json.loads(Path(name).read_text())
def sha(name):return hashlib.sha256(Path(name).read_bytes()).hexdigest()
def paired(ds):
    up=sum(x>0 for x in ds);down=sum(x<0 for x in ds);n=up+down
    p=min(1,2*sum(math.comb(n,i) for i in range(min(up,down)+1))/2**n) if n else None
    return dict(median=st.median(ds),lo=min(ds),hi=max(ds),up=up,down=down,tie=len(ds)-n,p=p)
for line in Path('checksums').read_text().splitlines():
    digest,name=line.split()
    assert sha(name)==digest
rules=read('rules.json');sizes=read('size.json')
arms='ABCD';rows={t:{} for t in rules}
for j,t,v,a in read('jobs.json'):
    r=read('observations/'+j+'.json')
    assert [r[k] for k in ('id','task','version','arm')]==[j,t,v,a]
    assert r['code']==0 and r['models']==['gpt-6.3-astra'] and r['patch_sha256']==sha('patches/'+j+'.diff')
    tr=r['trace']
    assert list(r['scores'])==list(rules[t])
    x,y,z=(r['usage'][k] for k in ('input_tokens','cached_input_tokens','output_tokens'))
    assert [x,y,z]==[sum(q) for q in zip(*tr['usage'])]
    initial=tr['usage'][0]
    seen=tr['visible']=={'A':[],'B':['lite'],'C':['project'],'D':['project']}[a]
    vals=list(r['scores'].values())
    calls=tr['commands']
    assert len(calls)==r['commands']
    assert a not in rows[t]
    rows[t][a]=dict(job=j,seconds=r['elapsed'],tokens=x-y+z,input=x,cached=y,output=z,gross=x+z,first=initial[0]-initial[1]+initial[2],
        ok=sum(vals),example=int(vals[0]),other=sum(vals[1:]),legacy=int(vals[-1]),perfect=int(all(vals)),checks=r['scores'],
        suite=int(r['suite']['exit']==0),scope=int(r['scope_ok']),visible=int(seen),router=sum(c['router'] for c in calls),
        tests=int(any(c['test'] and not c['exit'] and c['go_ok'] for c in calls)),vet=int(any(c['vet'] and not c['exit'] for c in calls)),
        authored=int(bool(r['added_tests'])),formatted=int(not r['gofmt']),commands=len(calls),responses=len(tr['usage']))
assert len(rows)==6 and all(set(x)==set(arms) for x in rows.values())
tot={}
for a in arms:
    tasks=[x[a] for x in rows.values()]
    z={key:round(sum(x[key] for x in tasks),4) for key in tasks[0] if key not in ('job','checks')}
    z['duration_median']=st.median(x['seconds'] for x in tasks)
    z['size']=0 if a=='A' else sizes[a]['tokens']
    tot[a]=z
def compare(a,b):
    def delta(key):return paired([x[a][key]-x[b][key] for x in rows.values()])
    return dict(ok=delta('ok'),tokens=delta('tokens'),duration=delta('seconds'),ratio=tot[a]['tokens']/tot[b]['tokens'],
        inside=sum(.95<=x[a]['tokens']/x[b]['tokens']<=1.05 for x in rows.values()),
        omit={t:(tot[a]['tokens']-x[a]['tokens'])/(tot[b]['tokens']-x[b]['tokens']) for t,x in rows.items()})
contrast={a+b:compare(a,b) for a,b in ['BA','CA','DA','CB','DC']}
for a,v in tot.items():
    ratio=v['tokens']/tot['A']['tokens']
    v.update(ratio=ratio,gates=dict(adherence=v['ok']/36>=.98,budget=.95<=ratio<=1.05,legacy=v['legacy']==6,suites=v['suite']==6,scope=v['scope']==6,router=v['router']==0,size=v['size']<=200))
    v['passed']=all(v['gates'].values())
a,b,c,d=tot.values()
hyp=[b['ok']>a['ok'],c['ok']>b['ok'],d['ok']>c['ok'] and d['other']>=c['other'],d['passed']]
outcome='inconclusive' if any(z['visible']!=6 for z in tot.values()) else 'passed' if hyp[-1] else 'failed'
s=dict(outcome=outcome,hypotheses=hyp,totals=tot,contrast=contrast,rows=rows,rules=rules)
Path('summary.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
with open('rules.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['任务','规则','检查行为','D 示例目标','旧接口检查','A 原生','B Lite','C 项目约定','D 项目约定+示例'])
    for t,defs in rules.items():
        for i,(k,label) in enumerate(defs.items()):
            w.writerow([t,k,label,i==0,i==5,*[int(rows[t][a]['checks'][k]) for a in arms]])
print(outcome,hyp)
for a,v in tot.items():print(a,v)
for t,x in rows.items():print(t,*[(a,x[a]['tokens'],[k for k,v in x[a]['checks'].items() if not v]) for a in arms])
for k,z in contrast.items():print(k,z['ok'],z['tokens'],z['inside'],[min(z['omit'].values()),max(z['omit'].values())])
