"""Summarize completed pairs. Run on a private copy after sealing."""
import json
from math import comb
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
def read(path):
    return json.loads((here/path).read_text())

def paired(points):
    if not points:
        return None
    a,b=zip(*points)
    delta=[y-x for x,y in points]
    return dict(n=len(points), total_A=sum(a), total_B=sum(b),
                median_A=median(a), median_B=median(b),
                ratio=sum(b)/sum(a) if sum(a) else None,
                median_delta=median(delta), range_delta=[min(delta),max(delta)])

def effect(pairs):
    av=sum(len(a["missed"]) for a,b in pairs)
    bv=sum(len(b["missed"]) for a,b in pairs)
    ag=sum(len(a["regressions"]) for a,b in pairs)
    bg=sum(len(b["regressions"]) for a,b in pairs)
    aw=sum(len(a["missed"])<len(b["missed"]) for a,b in pairs)
    bw=sum(len(b["missed"])<len(a["missed"]) for a,b in pairs)
    n=aw+bw
    return dict(pairs=len(pairs), opportunities=4*len(pairs),
                residual_A=av,residual_B=bv,net_removed=av-bv,
                relative_reduction=(av-bv)/av if av else None,
                guard_opportunities=14*len(pairs),regressions_A=ag,regressions_B=bg,
                distinct_A=sorted({m for a,b in pairs for m in a["missed"]}),
                distinct_B=sorted({m for a,b in pairs for m in b["missed"]}),
                wins_A=aw,wins_B=bw,ties=len(pairs)-n,
                sign_p=min(1,2*sum(comb(n,k) for k in range(min(aw,bw)+1))/2**n) if n else None)

diag=read("diagnostics.json")
rows={}
for f in sorted((here/"observations").glob("*.json")):
    r=read(f)
    d=diag[f.stem]
    u=r["usage"]
    legacy=read(here/"integration"/f.name)
    assert len(r["db"]["tests"])==18
    rows[f.stem]=dict(valid=r["confirmed"] and r["complete"],delivery=r["accepted"],
                     missed=r["missed"],regressions=r["regressions"],mode=r["modes"],
                     legacy_pass=sum(v=="pass" for v in legacy["states"].values()),
                     elapsed=r["wall_s"],tokens=u["input_tokens"]-u["cached_input_tokens"]+u["output_tokens"] if u else None,
                     files=len(r["changes"]),tests=len(r["tests_changed"]),cmd=r["commands"],
                     activated=r["activated"],budget_errors=d["budget_error_count"],
                     handoff_retries=d["handoff_retries"],bind_error=d["sandbox_bind_failure"],
                     doc_path=d["doc_path_in_command"],capacity=d["capacity_events"])

assert len(rows)==12
pairs={key[:-2]:(r,rows[key[:-1]+'B']) for key,r in rows.items() if key.endswith('-A')}
valid={k:(a,b) for k,(a,b) in pairs.items() if a['valid'] and b['valid']}
summary=dict(primary=effect(list(valid.values())),
             task={t:effect([p for k,p in valid.items() if k.startswith(t)]) for t in ('resolve','rollout','receipt')},
             delivered=[sum(r['delivery'] for k,r in rows.items() if k.endswith(arm)) for arm in "AB"],
             timing=paired([(a['elapsed'],b['elapsed']) for a,b in pairs.values()]),
             completed_timing=paired([(a['elapsed'],b['elapsed']) for a,b in valid.values()]),
             tokens=paired([(a['tokens'],b['tokens']) for a,b in pairs.values()
                            if a['tokens'] is not None and b['tokens'] is not None]), rows=rows)
(here/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
