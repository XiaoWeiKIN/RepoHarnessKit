"""Rebuild the frozen review scores from anonymous CLI observations and reviews."""
import math,sys,re,json,hashlib,csv,statistics as st
from pathlib import Path
sys.path.insert(0,'protocol')
from tasks import prompt,tasks
def load(name):return json.loads(Path(name).read_text())
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for line in Path('checksums').read_text().splitlines():
    h,n=line.split()
    assert digest(n)==h
guides=load('guides.json')
for h,text in guides['content'].items():assert hashlib.sha256(text.encode()).hexdigest()==h
controls=load('controls.json')
gold=load('key.json')
critical=dict(kit=[5],arch=[4],case=[4],research=[2,3],design=[2,3],ep=[1,3],bench=[3])
rows={k:{} for k in gold}
arms='ABCD'
for j,t,_,a in load('jobs.json'):
    r=load('observations/'+j+'.json')
    key=gold[t];file='answers/'+j+'.json'
    assert (r['id'],r['task'],r['arm'])==(j,t,a) and r['code']==0 and r['models']==['gpt-6.3-astra']
    g='' if a=='A' else guides['content'][guides['index'][('original' if a=='B' else 'compact')+'/'+t]['SKILL.md']]
    assert r['prompt_sha256']==hashlib.sha256(prompt(t,a,g,controls[t]['text']).encode()).hexdigest()
    assert digest(file)==r['answer_sha256']
    text=load(file)['text']
    try:v=json.loads(text)
    except ValueError:v={}
    verdict=v.get('verdicts','')
    valid=isinstance(verdict,str) and bool(re.fullmatch('[01]{6}',verdict))
    if not valid:verdict='------'
    reasons=v.get('findings',[])
    ok=valid and isinstance(reasons,list) and len(reasons)==6 and all(isinstance(z,str) and z.strip() for z in reasons)
    n,c,o=[r['usage'][k] for k in ('input_tokens','cached_input_tokens','output_tokens')]
    assert [n,c,o]==list(map(sum,zip(*r['responses'])))
    trace=r['trace'];x,y,z=r['responses'][0]
    assert len(trace)==r['commands'] and a not in rows[t]
    score=sum(i==k for i,k in zip(verdict,key))
    errors=sum(verdict[i-1]=='1' for i in critical.get(t,[]))
    attach=int(verdict[-1]==key[-1])
    rows[t][a]=dict(job=j,verdict=verdict,score=score,workflow=score-attach,attachment=attach,
         critical_errors=errors,reasons=int(ok),scope=int(r['scope_ok']),input=n,cached=c,output=o,
         tokens=n-c+o,gross=n+o,first=x-y+z,seconds=r['elapsed'],commands=len(trace),
         stdout_bytes=sum(q['bytes'] for q in trace),writing=int(any(q['writing'] for q in trace)),
         cli=sum(q['cli'] for q in trace),responses=len(r['responses']))
assert len(rows)==8 and all(set(x)==set(arms) for x in rows.values())
tot={a:{k:round(sum(x[a][k] for x in rows.values()),3) for k in rows['kit'][a] if k not in ['verdict','job']} for a in arms}
def diff(a,b,k):
    ds=[round(x[a][k]-x[b][k],4) for x in rows.values()]
    up=sum(x>0 for x in ds);down=sum(x<0 for x in ds);n=up+down
    p=min(1,2*sum(math.comb(n,i) for i in range(min(up,down)+1))/2**n) if n else None
    return dict(median=st.median(ds),lo=min(ds),hi=max(ds),up=up,down=down,tie=len(ds)-n,p=p)
contrasts={}
for a,b in ['CB','CA','DC','BA']:
    contrasts[a+b]=dict(ratio=tot[a]['tokens']/tot[b]['tokens'],tokens=diff(a,b,'tokens'),score=diff(a,b,'score'),seconds=diff(a,b,'seconds'),
       omit={t:(tot[a]['tokens']-x[a]['tokens'])/(tot[b]['tokens']-x[b]['tokens']) for t,x in rows.items()})
a,b,c,d=tot.values()
hyp=[contrasts['CB']['ratio']<=.8,c['score']>=b['score'] and c['critical_errors']<=b['critical_errors'],d['attachment']>=c['attachment'] and d['cli']<c['cli'],c['workflow']>a['workflow']]
passed=all(hyp[:2]) and c['reasons']==8 and all(x['scope']==8 for x in tot.values())
out=dict(outcome='passed' if passed else 'failed',hypotheses=hyp,totals=tot,contrasts=contrasts,rows=rows)
Path('summary.json').write_text(json.dumps(out,indent=2)+'\n')
with open('decisions.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['Skill','编号','陈述','关键权限项','预期','A 原生','B 完整版','C 精简版','D 精简版和预检'])
    for t,skill,topic,context,claims,key in tasks:
        for i,label in enumerate(claims+['附件 BR-001 可通过完整性核验']):
            w.writerow([skill,i+1,label,i+1 in critical.get(t,[]),gold[t][i],*[rows[t][a]['verdict'][i] for a in arms]])
print(out['outcome'],hyp)
for a,z in tot.items():print(a,z)
for t,v in rows.items():print(t,*[(v[a]['tokens'],v[a]['score']) for a in arms])
for name,z in contrasts.items():print(name,z['ratio'],z['tokens'],min(z['omit'].values()),max(z['omit'].values()))
