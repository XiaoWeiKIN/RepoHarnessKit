"""Read only portable evidence, generate summary on an unsealed copy."""
import json
from pathlib import Path
from statistics import median
from math import comb

here = Path(__file__).resolve().parent

def read(path):
    return json.loads((here/path).read_text())

def sign(less,more):
    n=less+more
    if not n:
        return None
    tail=sum(comb(n,i) for i in range(min(less,more)+1))
    return min(1.0,2*tail/2**n)

def contrast(pairs, key):
    # C minus comparator. Negative denotes lower resource use or fewer defects.
    points=[(x[key],y[key]) for x,y in pairs if x[key] is not None and y[key] is not None]
    if not points:
        return None
    baseline=[a for a,b in points]
    candidate=[b for a,b in points]
    deltas=[b-a for a,b in points]
    smaller=sum(v<0 for v in deltas)
    larger=sum(v>0 for v in deltas)
    return dict(n=len(points),baseline_total=sum(baseline),lite_total=sum(candidate),
                relative_reduction=1-sum(candidate)/sum(baseline) if sum(baseline)>0 else None,
                median_delta=median(deltas),range_delta=[min(deltas),max(deltas)],
                lower=smaller,higher=larger,tie=len(points)-smaller-larger,p=sign(smaller,larger))

def extract(r,diagnostic,legacy):
    valid=r['complete'] and r['confirmed']
    usage=r['usage'] or {}
    lite=r.get('lite')
    checks=lite['checks'] if lite else []
    pg_ok=bool(checks and checks[-1]['ok'] and checks[-1]['source']==lite['final_source'])
    return dict(valid=valid,accepted=r['accepted'],elapsed=r['wall_s'],commands=r['commands'],
                remaining=r['missed'],defects=len(r['missed']),new_guards=r['regressions'],
                regressions=len(r['regressions']),tests_changed=len(r['tests_changed']),unit=r['unit']['exit'],
                integration_failed=[k for k,v in legacy['states'].items() if v!='pass'],
                input=usage.get('input_tokens'),cached=usage.get('cached_input_tokens'),
                output=usage.get('output_tokens'),
                tokens=usage['input_tokens']-usage['cached_input_tokens']+usage['output_tokens'] if usage else None,
                total_with_cached=usage['input_tokens']+usage['output_tokens'] if usage else None,
                mode=r['modes'],activated=r['activated'],budget=diagnostic['budget_error_count'],
                bind=diagnostic['sandbox_bind_failure'],retries=diagnostic['handoff_retries'],
                reconnect=diagnostic['capacity_events'],pg_ok=pg_ok if lite else None,
                selected=len(lite['selection']['tests']) if lite else None,
                initial_failed=sum(v=='fail' for v in lite['initial']['states'].values()) if lite else None,
                reruns=len(checks),check_seconds=sum(c['seconds'] for c in checks),
                setup_s=lite['setup_s'] if lite else None)

diagnostics=read('diagnostics.json')
rows={p.stem:extract(read(p),diagnostics[p.stem],read(here/'integration'/p.name))
      for p in sorted((here/'observations').glob('*.json'))}
assert len(rows)==18
groups=sorted({n[:-2] for n in rows})
def compare(arm):
    pairs=[(rows[g+'-'+arm],rows[g+'-C']) for g in groups]
    ok=[(a,b) for a,b in pairs if a['valid'] and b['valid']]
    c={k:contrast(ok,k) for k in ('defects','regressions','tokens','total_with_cached','elapsed','commands')}
    c['all_elapsed']=contrast(pairs,'elapsed')
    return c

def totals(arm):
    all_rows=[rows[g+'-'+arm] for g in groups]
    valid=[r for r in all_rows if r['valid']]
    result=dict(completed=len(valid),delivered=sum(r['accepted'] for r in all_rows),opportunities=4*len(valid),
                guards=14*len(valid),pg_passes=sum(r['pg_ok'] is True for r in all_rows),
                missed_ids=sorted({k for r in valid for k in r['remaining']}))
    for k in ('input','cached','output','tokens','total_with_cached','defects','regressions',
              'commands','budget','retries','elapsed','reruns','check_seconds'):
        result[k]=sum(r[k] for r in valid if r[k] is not None)
    return result

summary=dict(arms={a:totals(a) for a in 'ABC'},vs_full=compare('B'),vs_native=compare('A'),rows=rows)
(here/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
