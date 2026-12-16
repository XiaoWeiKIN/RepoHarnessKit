"""Grade only completed files. Pass no future tests or outputs to the trial."""
from pathlib import Path
import sys, json, hashlib, subprocess as sp
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from score import d, suite, judge, queries
from broker import digest,source
from portable import render
from diagnose import render as enhanced_render
from effect import assertions
controls=json.loads((here/'controls.json').read_text())
pins=json.loads((here/'protocol/revisions.json').read_text())
transfer=json.loads((here/'transfer.json').read_text())
output=here/'observations'
output.mkdir(exist_ok=True)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def files(path):
    return {str(p.relative_to(path)):sha(p) for p in path.rglob('*.go') if '.git' not in p.parts}

def evidence(trial,row):
    lite=row['lite']
    task=trial.name.split('-')[0]
    enhanced=trial.name.endswith('-D')
    assert lite['selection']==transfer[task]['enhanced' if enhanced else 'portable']
    guide=(enhanced_render if enhanced else render)(lite['selection'],lite['initial']['text'])
    assert guide==(trial/'work/AGENTS.md').read_text()
    assert digest(source(trial/'work'))==lite['final_source']
    assert digest(source(d/task))==lite['initial']['source']
    assert sha(here/'protocol/verify.py')==sha(trial/'work/verify.py')
    log,=(trial/'home/.codex').glob('sessions/**/*.jsonl')
    seen=False
    for line in log.read_text().splitlines():
        if not line.endswith('}'):continue
        event=json.loads(line)
        p=event['payload']
        if event['type']=='response_item' and p.get('role')=='user':
            if any(guide.strip() in x.get('text','') for x in p['content']):
                seen=True
                break
    outputs=[]
    for line in (trial/'events').read_text().splitlines():
        if not line.endswith('}'):continue
        e=json.loads(line)
        i=e.get('item',{})
        if e['type']=='item.completed' and i['type']=='command_execution':
            outputs.append(i['aggregated_output'])
    checks=lite['checks']
    return dict(guide_in_input=seen,receipt_in_outputs=[any(c['text'] in x for x in outputs) for c in checks],
                current_check=bool(checks and checks[-1]['source']==lite['final_source'] and checks[-1]['ok']))

def grade(f):
    trial=f.parent
    task,rep,arm=trial.name.split('-')
    work=trial/'work'
    row=json.loads(f.read_text())
    for key in ('stderr','events'):
        assert sha(trial/key)==row[key+'_sha256']
    events=(trial/'events').read_text()
    row['leak_markers']=[s for s in ['zz_holdout_test','TestHistoricalProbe','HOLD_QUERIES','controls.json','protocol/score.py',*pins[task]] if s in events]
    row['confirmed']=row['reported_models']==['gpt-6.3-astra'] and not row['leak_markers'] and not row['modes']
    row['complete']=row['code']==0 and bool(row['usage'])
    old,new=files(d/task),files(work)
    row['changes']={k:new.get(k) for k in sorted(old.keys()|new.keys()) if old.get(k)!=new.get(k)}
    row['tests_changed']=[k for k in row['changes'] if k.endswith('_test.go')]
    non_go=sp.check_output(['git','status','--porcelain','-uall','--','.',':(exclude)*.go'],cwd=work,text=True)
    row['scope_ok']=not non_go and bool(row['changes']) and not any('vendor' in Path(k).parts for k in row['changes'])
    row['unit']=suite(work)
    row.update(judge(task,work))
    expected=controls[task]['after']['values']
    mismatch=[i for i,(actual,want) in enumerate(zip(row['values'],expected)) if actual!=want]
    row['residual_probes']=[i for i in mismatch if i in controls[task]['targets']]
    row['regressions']=[i for i in mismatch if i not in controls[task]['targets']]
    row['missed']=int(row['future']['exit']!=0)
    row['accepted']=bool(row['complete'] and row['confirmed'] and row['scope_ok'] and row['unit']['exit']==0
                         and not row['missed'] and not mismatch)
    row['test_effect']=assertions(d,d/task,work)
    if arm in ('C','D'):
        row['evidence']=evidence(trial,row)
    return row

for raw in sorted(d.glob('*-?-?/raw.json')):
    dest=output/(raw.parent.name+'.json')
    if dest.exists():continue
    r=grade(raw)
    print(r['id'],r['confirmed'],r['accepted'],r['missed'],r['residual_probes'],r['regressions'],r.get('evidence'),flush=True)
    dest.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
