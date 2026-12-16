"""Distinguish active coverage, prompt visibility and final conformance."""
import sys,json
from pathlib import Path
d=Path(sys.argv[1]).resolve()
def load(p):return json.loads((d/p).read_text())
s=load('summary.json')
flow=load('workflow.json')
out={}
for t in {x['task'] for x in s['rows']}:
    b,h=[next(r for r in s['rows'] if r['task']==t and r['arm']==a) for a in 'BH']
    def active(x):
        f=flow[x['id']]
        return set(f['resolved'])|{k for k,m in s['rules'].items() if m['spec'] in f['whole']}
    old,new=active(b),active(h)
    diff=dict(added=sorted(new-old),dropped=sorted(old-new),
              dropped_in_rubric=sorted((old-new)&set(h['scores'])),
              gains=[k for k,val in h['scores'].items() if val and not b['scores'][k]],
              losses=[k for k,val in b['scores'].items() if val and not h['scores'][k]])
    print(t,diff)
    out[t]=diff
(d/'coverage.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
