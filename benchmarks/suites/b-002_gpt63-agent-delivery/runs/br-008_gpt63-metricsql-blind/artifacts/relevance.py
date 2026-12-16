"""Post-hoc diagnostics on pre-existing functions modified by upstream patches."""
import json, re, difflib, sys
from pathlib import Path
here=Path(__file__).resolve().parent
root=Path(sys.argv[1])
def functions(directory):
    result={}
    for path in sorted(directory.rglob('*.go')):
        if 'vendor' in path.parts:
            continue
        text=path.read_text()
        matches=list(re.finditer(r'(?m)^func (?:\([^)]+\) )?(\w+)\(',text))
        for i,m in enumerate(matches):
            start=m.start()
            # Include full signature to distinguish methods with the same name.
            signature=text[start:text.index('\n',start)]
            end=matches[i+1].start() if i+1<len(matches) else len(text)
            block=text[start:end]
            function=block.split('\n}',1)[0]
            result[(str(path.relative_to(directory)),m[1],signature)]=function
    return result
relevance={}
for task,v in json.loads((here/'transfer.json').read_text()).items():
    old=functions(root/task)
    new=functions(root/'reference'/task)
    changed={(p,sym) for (p,sym,sig),body in old.items() if new.get((p,sym,sig))!=body}
    data={}
    for field,label in [('sources','symbol'),('tests','name')]:
        expected={x for x in changed if x[0].endswith('_test.go')==(field=='tests')}
        selected={(x['path'],x[label]) for x in v['portable'][field]}
        data[field]=dict(changed=sorted(expected),retrieved=sorted(selected),intersection=sorted(expected&selected),
                         files_in_common=sorted({f for f,s in expected}&{f for f,s in selected}))
    relevance[task]=data
(here/'relevance.json').write_text(json.dumps(relevance,indent=2)+'\n')
