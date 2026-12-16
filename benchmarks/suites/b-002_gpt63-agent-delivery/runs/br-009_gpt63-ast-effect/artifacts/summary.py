"""Portable, session-level statistics. Do not pool query cases as independent repairs."""
from pathlib import Path
from statistics import median
from math import comb
import json
here=Path(__file__).resolve().parent
def read(file):
    return json.loads((here/file).read_text())
trace=read('diagnostics.json')
controls=read('controls.json')
rows={}
for f in sorted((here/'observations').glob('*.json')):
    row=read(f)
    key=f.stem
    task=key.split('-')[0]
    usage=row['usage'] or {}
    ev=row.get('evidence',{})
    lite=row.get('lite',{})
    rows[key]=dict(valid=row['complete'] and row['confirmed'],accepted=row['accepted'],
                   mode=row['modes'],code=row['code'],unit_exit=row['unit']['exit'],
                   elapsed=row['wall_s'],cmd=row['commands'],defect=row['missed'],
                   query_misses=row['residual_probes'],guards=row['regressions'],
                   target_n=len(controls[task]['targets']),guard_n=len(row['values'])-len(controls[task]['targets']),
                   probes=len(row['residual_probes']),regressions=len(row['regressions']),
                   input=usage.get('input_tokens'),cached=usage.get('cached_input_tokens'),
                   output=usage.get('output_tokens'),
                   tokens=usage['input_tokens']-usage['cached_input_tokens']+usage['output_tokens'] if usage else None,
                   including_cache=usage['input_tokens']+usage['output_tokens'] if usage else None,
                   checks=len(lite.get('checks',[])),current_check=ev.get('current_check'),
                   guide=ev.get('guide_in_input'),guide_bytes=lite.get('guide_bytes'),
                   retries=trace[key]['handoff_retries'],budget=trace[key]['budget_error_count'],
                   test_files=len(row['tests_changed']),test_status=row['test_effect']['status'],
                   red_green=int(row['test_effect']['status']=='red_green'),
                   setup_s=lite.get('setup_s',0),verification_s=sum(c['seconds'] for c in lite.get('checks',[])))
assert len(rows)==18

def compare(points):
    if not points:
        return None
    x,y=zip(*points)
    diff=[b-a for a,b in points]
    lower=sum(v<0 for v in diff)
    higher=sum(v>0 for v in diff)
    n=lower+higher
    p=min(1,2*sum(comb(n,i) for i in range(min(lower,higher)+1))/2**n) if n else None
    return dict(n=len(points),baseline_total=sum(x),enhanced_total=sum(y),
                reduction=1-sum(y)/sum(x) if sum(x) else None,
                paired_median_delta=median(diff),range_delta=[min(diff),max(diff)],
                lower=lower,higher=higher,tied=len(diff)-n,sign_p=p)

def paired(arm):
    pairs=[(rows[k[:-1]+arm],r) for k,r in rows.items() if k.endswith('-D')]
    valid=[(x,y) for x,y in pairs if x['valid'] and y['valid']]
    result={k:compare([(x[k],y[k]) for x,y in valid]) for k in
            ('defect','probes','regressions','red_green','tokens','including_cache','elapsed','cmd')}
    result['all_elapsed']=compare([(x['elapsed'],y['elapsed']) for x,y in pairs])
    return result

def totals(arm):
    trials={k:r for k,r in rows.items() if k.endswith('-'+arm)}
    valid={k:r for k,r in trials.items() if r['valid']}
    result=dict(completed=len(valid),delivered=sum(t['accepted'] for t in trials.values()),
                final_verification=sum(t['current_check'] is True for t in trials.values()),
                missed_tasks=sorted({k.split('-')[0] for k,r in valid.items() if r['defect']}))
    for field in ('defect','probes','target_n','regressions','guard_n','input','cached','output','tokens',
                  'including_cache','elapsed','cmd','checks','retries','budget','red_green','setup_s','verification_s'):
        result[field]=sum(r[field] for r in valid.values())
    return result
result=dict(arms={a:totals(a) for a in 'ACD'},vs_lexical=paired('C'),vs_native=paired('A'),rows=rows)
(here/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
