"""Compute paired descriptive results using only portable records."""
import json
import math
from pathlib import Path
from statistics import median, mean

here = Path(__file__).resolve().parent
diagnostics = json.loads((here / "diagnostics.json").read_text())
rows = {}
for path in sorted((here / "observations").glob("*.json")):
    r = json.loads(path.read_text())
    d = diagnostics[r["id"]]
    u = r["usage"]
    assert r["reported_models"] == ["gpt-6.3-astra"]
    assert bool(r["modes"]) == r["id"].endswith("-B")
    rows[r["id"]] = dict(passed=int(r["accepted"]), elapsed=r["wall_s"],
        tokens=u["input_tokens"] - u["cached_input_tokens"] + u["output_tokens"] if u else None,
        commands=r["commands"], first_edit=d["first_file_change_s"],
        retry=d["handoff_retries"], blocked=d["pretool_blocks"],
        req_calls=sum(op == "requirements" for _,op,_ in d["router_commands"]))
assert len(rows) == 12

def stats(names):
    pairs = [(rows[k+"-A"],rows[k+"-B"]) for k in names]
    w = sum(b["passed"] > a["passed"] for a,b in pairs)
    l = sum(b["passed"] < a["passed"] for a,b in pairs)
    n = w+l
    result = dict(n=len(names), B_wins=w, A_wins=l, ties=len(names)-n,
                  p=min(1, 2*sum(math.comb(n,i) for i in range(min(w,l)+1))/2**n) if n else None)
    for k in ["elapsed","tokens","commands","first_edit"]:
        valid = [(a[k],b[k]) for a,b in pairs if a[k] is not None and b[k] is not None]
        if not valid:
            continue
        a,b = zip(*valid)
        delta = [y-x for x,y in valid]
        result[k] = dict(n=len(valid), A_median=median(a), B_median=median(b),
                         A_mean=mean(a), B_mean=mean(b), ratio_of_sums=sum(b)/sum(a),
                         paired_median=median(delta), paired_range=[min(delta),max(delta)])
    return result

names = sorted({k[:-2] for k in rows})
clean = [k for k in names if not any(diagnostics[k+"-"+arm]["capacity_events"] for arm in "AB")]
summary = dict(all=stats(names), exploratory_no_capacity=stats(clean),
               exploratory_fixes_no_capacity=stats([k for k in clean if not k.startswith("sampling")]), fixes=stats([k for k in names if not k.startswith("sampling")]),
               tests=stats([k for k in names if k.startswith("sampling")]), rows=rows)
(here/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
