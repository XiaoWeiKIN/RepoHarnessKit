"""Function-level, receiver-aware ranking evaluation. Rank first, inspect the patch only afterwards."""
import json,sys,tempfile,subprocess as sp,shutil
from pathlib import Path
import diagnose
from portable import discover
here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()

def tree(path):
    return json.loads(sp.check_output([str(root/'index'),str(path)]))['functions']

def key(fn):
    return (fn['Path'],fn['Receiver'],fn['Name'])

def evaluate(before,after,lex,ast):
    seed,fix=tree(before),tree(after)
    parent={(f['Path'],f['Start']):key(f) for f in seed}
    after_bodies={key(f):f['Body'] for f in fix}
    changed={key(x) for x in seed if x['Body']!=after_bodies.get(key(x))}
    assert changed
    def score(items):
        selected=[parent[(i['path'],i['line'])] for i in items]
        hits=[i for i,f in enumerate(selected,1) if f in changed]
        return dict(top=selected,positions=hits,top1=1 in hits,top5=bool(hits),
                    precision=len(hits)/len(items),recall=len(hits)/len(changed),
                    reciprocal_rank=1/min(hits) if hits else 0)
    return dict(gold=sorted(changed),lexical=score(lex),ast=score(ast))

def additional(before,after,q,spec):
    # Only the public API driver changes. Ranking, instrumentation and candidate budget stay frozen.
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        driver=Path(tmp)
        text=(here/'exercise.go').read_text()
        if spec['api']!='Parse':
            text=text.replace('return string(n.AppendString(nil)), nil',
                'if api=="Validate" {return fmt.Sprint(IsLikelyInvalid(n)),nil}; if api=="Optimize"{n=Optimize(n)};return string(n.AppendString(nil)), nil')
        assert spec['api']=='Parse' or 'IsLikelyInvalid' in text
        (driver/'exercise.go').write_text(text)
        shutil.copyfile(here/'trace.go',driver/'trace.go')
        diagnose.here=driver
        lex=discover(before,q)
        plan=diagnose.analyze(root,before,q,spec)
        _,original=diagnose.execute(root,before,spec,False)
        _,fixed=diagnose.execute(root,after,spec,False)
        assert [r['value'] for r in original]==[r['value'] for r in plan['examples']]
        result=evaluate(before,after,lex['sources'],plan['sources'])
        result.update(original=original[0]['value'],fixed=fixed[0]['value'],difference=original[0]['value']!=fixed[0]['value'])
        diagnose.here=here
        return result

results={}
for t,r in json.loads((root/'transfer.json').read_text()).items():
    results[t]=evaluate(root/t,root/'reference'/t,r['portable']['sources'],r['enhanced']['sources'])
for t,p in json.loads((here/'extra.json').read_text()).items():
    folder=root/'extra'/t
    results[t]=additional(folder/'seed',folder/'fixed',p['q'],p['spec'])
    results[t]['pins']=(folder/'pins').read_text().splitlines()
for t,v in results.items():
    print(t,v['gold'],v['lexical']['positions'],v['ast']['positions'],v.get('difference'),flush=True)
(root/'localization.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
