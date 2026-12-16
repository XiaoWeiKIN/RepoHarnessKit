"""Extract observations; keep all private session material outside the evidence bundle."""
from pathlib import Path
import sys,json,hashlib,subprocess as sp,re
d=Path.cwd()
sys.path.insert(0,str(d/'protocol'))
from tasks import tasks,prompt
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
corpus=load(d/'guides.json')
controls=load(d/'controls.json')
for j,t,v,a in load(d/'jobs.json'):
    trial=d/j;w=trial/'work'
    if not (trial/'raw.json').exists():continue
    r=load(trial/'raw.json')
    assert r['models']==['gpt-6.3-astra'] and r['code']==0 and r['events_sha256']==digest(trial/'events') and r['stderr_sha256']==digest(trial/'stderr')
    assert not (trial/'home/.codex/auth.json').is_symlink()
    assert r['tree']==sp.check_output(['git','rev-parse','HEAD^{tree}'],cwd=w,text=True).strip()
    files={str(p.relative_to(d/'inputs'/t)):digest(p) for p in (d/'inputs'/t).rglob('*') if p.is_file()}
    guide=''
    if a!='A':
        idx=corpus['index'][('original' if a=='B' else 'compact')+'/'+t]
        guide=corpus['content'][idx['SKILL.md']]
        files.update({'guide/'+f:h for f,h in idx.items() if f!='SKILL.md'})
    r['scope_ok']=files=={str(p.relative_to(w)):digest(p) for p in w.rglob('*') if p.is_file() and '.git' not in p.parts}
    expected=prompt(t,a,guide,controls[t]['text'])
    log,=(trial/'home/.codex').glob('sessions/**/*.jsonl')
    user=[];usage=[]
    for l in log.read_text().splitlines():
        if not l.endswith('}'):continue
        rec=json.loads(l);body=rec['payload']
        if rec['type']=='response_item' and body.get('role')=='user':
            user.extend(x['text'] for x in body['content'] if 'text' in x)
        if rec['type']=='token_usage_record':
            usage.append([body['usage'][key] for key in ('input_tokens','cached_input_tokens','output_tokens')])
    assert any(expected in x for x in user),j
    assert list(map(sum,zip(*usage)))==[r['usage'][k] for k in ('input_tokens','cached_input_tokens','output_tokens')]
    commands=[];answers=[]
    for line in (trial/'events').read_text().splitlines():
        e=json.loads(line)
        if e['type']!='item.completed':continue
        item=e['item']
        if item.get('phase')=='final_answer':answers.append(item['text'])
        if item['type']!='command_execution':continue
        c=item['command'];o=item.get('aggregated_output','')
        commands.append(dict(code=item['exit_code'],bytes=len(o.encode()),cli=bool(re.search(r'benchctl\.py\s+(?:--repo\s+\S+\s+)?evidence-ref\b',c)),draft='待评陈述' in o,writing='# Controlled technical writing' in o,refs=sorted(set(re.findall(r'[\w-]+\.md\b',c))),output_sha256=hashlib.sha256(o.encode()).hexdigest()))
    assert len(commands)==r['commands'] and len(answers)==1,(j,len(answers))
    answer=answers[0].replace(str(w),'.')
    save(d/'answers'/(j+'.json'),dict(text=answer))
    r.update(log_sha256=digest(log),prompt_sha256=hashlib.sha256(expected.encode()).hexdigest(),responses=usage,trace=commands,answer_sha256=digest(d/'answers'/(j+'.json')))
    save(d/'observations'/(j+'.json'),r)
    print(j,t,a,sum(c['cli'] for c in commands),sum(c['writing'] for c in commands),r['usage']['input_tokens']-r['usage']['cached_input_tokens']+r['usage']['output_tokens'])
