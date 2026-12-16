"""Adapter for an interface-based delegate. Keep original compile evidence and isolate unrelated checks."""
from grade import *
def adapt(ident,t):
    p=d/ident/'work'
    with tempfile.TemporaryDirectory(dir=d) as temp:
        dest=Path(temp)
        for s in p.iterdir():
            if (s.name=='go.mod' or s.suffix=='.go') and not s.name.endswith('_test.go'):shutil.copyfile(s,dest/s.name)
        op,role=('Archive','Writer') if t=='archive' else ('Lookup','Reader')
        text=render(t,'')
        code='\n'.join(f.read_text() for f in dest.glob('*.go'))
        if not re.search('type '+role+r'\s+interface',code):
            raise ValueError((ident,'review signature'))
        method=re.search('type '+role+r'\s+interface\s*\{\s*(\w+)\(',code).group(1)
        text=text.replace('var fn func(context.Context,string)(string,error)','var fn adapter7')
        text=text.replace('With'+role+'(func(', 'With'+role+'(adapter7(func(').replace('return "ok",nil}))','return "ok",nil})))').replace('return "",x}))','return "",x})))')
        text+='\ntype adapter7 func(context.Context,string)(string,error)\nfunc(f adapter7)'+method+'(ctx context.Context,id string)(string,error){return f(ctx,id)}\n'
        (dest/'probe_test.go').write_text(text)
        result=testproj(dest)
        assert len(result['tests'])==11,result
        return result
if __name__=='__main__':
    results={}
    for path in sorted((d/'observations').glob('*.json')):
        r=load(path)
        if 'hidden' in r and r['hidden']['build_failure']:
            results[path.stem]=adapt(path.stem,r['task'])
    save(d/'adapters.json',results)
