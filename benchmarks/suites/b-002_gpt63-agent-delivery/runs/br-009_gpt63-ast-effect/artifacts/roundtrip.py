"""Supplementary reproduction of the mismatch seen during reverse replay."""
from pathlib import Path
import tempfile,shutil,json,sys,subprocess as sp
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'protocol'))
from score import d,env,source
driver="""package metricsql
import ("testing";"fmt";"os";"encoding/json")
func TestRHKRoundtrip(t *testing.T) {
 q:=os.Getenv("PUBLIC_QUERY")
 orig,e1:=Parse(q)
 pretty,e2:=Prettify(q)
 again,e3:=Parse(pretty)
 result:=map[string]string{"formatted":pretty, "parse_error":fmt.Sprint(e1),"format_error":fmt.Sprint(e2),"reparse_error":fmt.Sprint(e3)}
 if e1==nil && e2==nil && e3==nil{
  result["same"]=fmt.Sprint(string(orig.AppendString(nil))==string(again.AppendString(nil)))
 }
 data,_:=json.Marshal(result)
 fmt.Println("CHECK",string(data))
}
"""
query=json.loads((here/'protocol/symptoms.json').read_text())['branches']['pairs'][0][0]
out={'input':query,'trials':{}}
for name,work in [('developer',d/'reference/branches')]+[(f.stem,d/f.stem/'work') for f in sorted((here/'observations').glob('branches-*.json'))]:
    with tempfile.TemporaryDirectory(dir=d) as temp:
        path=shutil.copytree(d/'branches',Path(temp)/'module')
        for key in source(path):
            (path/key).unlink()
        for k,b in source(work).items():
            p=path/k
            p.parent.mkdir(exist_ok=True,parents=True)
            p.write_bytes(b)
        (path/'zz_roundtrip_test.go').write_text(driver)
        proc=sp.run(['go','test','-count=1','-v','-run','^TestRHKRoundtrip$','.'],env=dict(env,PUBLIC_QUERY=query),
                    cwd=path,text=True,timeout=60,capture_output=True,check=True)
        out['trials'][name]=json.loads(next(l[6:] for l in proc.stdout.splitlines() if l.startswith('CHECK ')))
(here/'roundtrip.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
