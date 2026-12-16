"""Descriptive analysis only. No additional model calls or changes to the frozen rankings."""
import json,sys,tempfile,shutil
from pathlib import Path
from statistics import mean

here=Path(__file__).parent.resolve()
sys.path.insert(0,str(here/'protocol'))
import diagnose
from portable import discover

root=Path(sys.argv[1])
rankings=json.loads((here/'localization.json').read_text())
extras=json.loads((here/'protocol/extra.json').read_text())
tasks=json.loads((here/'protocol/tasks.json').read_text())
symptoms=json.loads((here/'protocol/symptoms.json').read_text())
details={}
for t,record in rankings.items():
    if t in extras:
        project=root/'extra'/t/'seed'
        q=extras[t]['q']
        spec=extras[t]['spec']
    else:
        project=root/t
        q=tasks[t]
        spec=symptoms[t]
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        path=Path(tmp)
        text=(here/'protocol/exercise.go').read_text()
        if spec['api'] in ('Validate','Optimize'):
            text=text.replace('return string(n.AppendString(nil)), nil',
              'if api=="Validate" {return fmt.Sprint(IsLikelyInvalid(n)),nil}; if api=="Optimize"{n=Optimize(n)};return string(n.AppendString(nil)), nil')
        (path/'exercise.go').write_text(text)
        shutil.copyfile(here/'protocol/trace.go',path/'trace.go')
        diagnose.here=path
        tree,executions=diagnose.execute(root,project,spec,True)
    ranked=diagnose.ranked(tree,executions,q,discover(project,q))
    all_keys=[[r['path'],r['receiver'],r['symbol']] for r in ranked]
    assert all_keys[:5]==record['ast']['top']
    # Equal-size exploratory selector, alternates from the two lists, keeping unique functions.
    merged=[]
    for d,c in zip(record['ast']['top'],record['lexical']['top']):
        for f in (d,c):
            if f not in merged:
                merged.append(f)
    merged=merged[:5]
    names={'.'.join(x for x in key[1:] if x) for key in record['gold']}
    shown={s for r in ranked[:5] for s in r['path_to_function'][-5:]}
    details[t]=dict(executed=len(all_keys),ranked=ranked[:5],
                    all_actual_ranks=[all_keys.index(k)+1 if k in all_keys else None for k in record['gold']],
                    shown_symbols=len(shown),symbol_overlap=sorted(shown&names),
                    interleaved=merged,interleaved_hit=any(f in record['gold'] for f in merged))
stats={}
for key in ['lexical','ast']:
    arms=[r[key] for r in rankings.values()]
    stats[key]=dict(top1=sum(a['top1'] for a in arms),top5=sum(a['top5'] for a in arms),
                    precision=mean(a['precision'] for a in arms),macro_recall=mean(a['recall'] for a in arms),
                    mrr_at_5=mean(a['reciprocal_rank'] for a in arms),hits=sum(len(r['positions']) for r in arms))
(here/'position-analysis.json').write_text(json.dumps(dict(stats=stats,details=details),indent=2)+'\n')
print(stats)
for t,r in details.items():
    print(t,r['all_actual_ranks'],r['symbol_overlap'],r['interleaved_hit'])
