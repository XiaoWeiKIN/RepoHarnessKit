"""Retrieve exactly one current decision using the operation in the request."""
import json,re

def guide(path,request):
    names=set(re.findall(r'[A-Za-z][A-Za-z0-9_]+',request))
    hits=[r for r in json.loads(path.read_text()) if r['operation'] in names and r['status']=='active']
    if len(hits)!=1:
        raise ValueError('Current business decision missing or ambiguous')
    r=hits[0]
    return f"业务记录 {r['id']}（{r['operation']}，当前生效）{r['decision']}\n"
