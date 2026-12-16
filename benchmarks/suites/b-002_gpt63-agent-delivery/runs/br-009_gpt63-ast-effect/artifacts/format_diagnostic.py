"""Supplementary diagnostic only: retain reparsing and idempotence but log exact string mismatches."""
from pathlib import Path
import json, sys, tempfile, shutil, subprocess as sp
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from score import env, d, source

def replay(work):
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        project=shutil.copytree(d/'reference/format',Path(tmp)/'check')
        for p in source(project):
            (project/p).unlink()
        for p,b in source(work).items():
            path=project/p
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_bytes(b)
        tests=project/'prettifier_test.go'
        original=tests.read_text()
        expected='t.Fatalf("unexpected query after prettifying;'
        assert original.count(expected)==1
        assert 'result2 != result' in original and 'string(sExpected) != string(sGot)' in original
        tests.write_text(original.replace(expected,'t.Logf("exact mismatch for %q;',1).replace('result, resultExpected)','s, result, resultExpected)',1))
        r=sp.run(['go','test','-count=1','-run','^TestPrettifySuccess$','-v','.'],cwd=project,
                 env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True,timeout=60)
        return dict(exit=r.returncode,exact_mismatches_before_stop=r.stdout.count('exact mismatch for'),
                    details=r.stdout.replace(str(project),'<project>')[:3500])
result={'reference':replay(d/'reference/format'),'parent':replay(d/'format')}
assert result['reference']['exit']==0 and not result['reference']['exact_mismatches_before_stop']
for file in sorted((here/'observations').glob('format-*.json')):
    result[file.stem]=replay(d/file.stem/'work')
(here/'format-diagnostic.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
for name,row in result.items():
    print(name,row['exit'],row['exact_mismatches_before_stop'])
