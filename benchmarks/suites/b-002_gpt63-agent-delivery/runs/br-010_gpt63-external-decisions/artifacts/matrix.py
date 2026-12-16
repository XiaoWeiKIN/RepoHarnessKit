"""Additional input combinations, scored descriptively after protocol freeze."""
from grade import *
from cases import source,module
from itertools import product
def grid(t,v):
    if t=='fleet':
        for age,h,env in product([0,89,90,91,179,180,181,600],['nil','&yes','&no'],['test','prod']):
            ok=age<[90,180][v] and h!='&no' and (not v or h!='nil') and (v or env!='test')
            yield f'Healthy:{h},Environment:"{env}"',age,bool(ok)
    if t=='alert':
        for state,count in product(['APPLIED','FAILED','TIMED_OUT','UNSUPPORTED','WAITING_ACK','APPLYING'],[1,2,3,4,5,6]):
            ok=state=='FAILED' or state==['TIMED_OUT','UNSUPPORTED'][v] or (state=='WAITING_ACK' and count>=[5,3][v])
            yield f'State:"{state}",AttemptCount:{count}',None,ok
    if t=='batch':
        for status,g in product(['APPLIED','QUEUED','FAILED','TIMED_OUT','SUPERSEDED'],[0,1,5]):
            ok=status=='APPLIED' or status==['FAILED','TIMED_OUT'][v] or (v==0 and status=='SUPERSEDED' and g>0)
            yield f'Status:"{status}",DesiredGeneration:{g}',None,ok
    if t=='binding':
        for scope,on,priority in product(['WORKSPACE','INSTANCE','SERVICE','ENVIRONMENT'],[False,True],[1,39,40,41,79,80,81,100]):
            ok=on and (scope=='WORKSPACE' or scope==['INSTANCE','ENVIRONMENT'][v] or (scope=='SERVICE' and priority>=[80,40][v]))
            yield f'ScopeType:"{scope}",Enabled:{str(on).lower()},Priority:{priority}',None,ok
    if t=='release':
        for status,rollback,policy,actor in product(['COMPLETED','RUNNING'],['nil','&id'],['nil','&id'],['bot/report','alice','bob']):
            ok=status=='COMPLETED' and (rollback=='nil' if not v else policy=='nil' and not actor.startswith('bot/'))
            yield f'Status:"{status}",RollbackOfReleaseID:{rollback},PolicyRevisionID:{policy},RequestedBy:"{actor}"',None,ok
    if t=='audit':
        for event,actor in product(['CONFIG_FAILED','CONFIG_APPLIED','CONFIG_OFFERED','CONFIG_ACK_STALE','CONFIG_UNSUPPORTED'],['AGENT','ADMIN']):
            ok=event=='CONFIG_FAILED' or event in (['CONFIG_OFFERED'] if not v else ['CONFIG_ACK_STALE','CONFIG_UNSUPPORTED'])
            yield f'EventType:"{event}",ActorType:"{actor}"',None,ok

def check(job):
    ident,t,v,a=job
    p=d/'grid'/(ident+'.json')
    if p.exists():return
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        path=shutil.copytree(d/'seed',Path(tmp)/'project')
        pkg=path/'internal/report'
        pkg.mkdir()
        if a=='ref':
            write(pkg/'impl.go',source(t,[v]*3))
        else:
            for f in (d/ident/'work/internal/report').glob('*.go'):
                if not f.name.endswith('_test.go'):shutil.copyfile(f,pkg/f.name)
        f,typ=cases[t][:2]
        src=f'package report\nimport ("testing"; repo "{module}")\nfunc TestGrid(t *testing.T){{yes,no,id:=true,false,"r";_,_,_=yes,no,id\n'
        samples=list(grid(t,v))
        for i,(fields,age,want) in enumerate(samples):
            call=f+'(repo.'+typ+'{'+fields+'}'+(', '+str(age) if age is not None else '')+')'
            src+='if '+call+'!='+str(want).lower()+' {t.Errorf("case%d",'+str(i)+')}\n'
        write(pkg/'grid_test.go',src+'}\n')
        code,txt=go(path,'./internal/report')
        import re
        failed=[int(i) for i in re.findall(r'grid_test.go:\d+: case(\d+)',txt)]
        assert bool(code)==bool(failed) and (a!='ref' or not code),txt[:300]
        p.write_text(json.dumps(dict(id=ident,n=len(samples),failed=failed),indent=2)+'\n')
if __name__=='__main__':
    (d/'grid').mkdir(exist_ok=True)
    refs=[(t+str(v),t,v,'ref') for t in cases for v in [0,1]]
    jobs=[j for j in json.loads((d/'jobs.json').read_text()) if (out/(j[0]+'.json')).exists()]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(check,refs+jobs))
    for a in 'ABH':
        rows=[json.loads((d/'grid'/(j[0]+'.json')).read_text()) for j in jobs if j[3]==a]
        print(a,len(rows),sum(len(r['failed']) for r in rows),sum(r['n'] for r in rows),sum(not r['failed'] for r in rows))
