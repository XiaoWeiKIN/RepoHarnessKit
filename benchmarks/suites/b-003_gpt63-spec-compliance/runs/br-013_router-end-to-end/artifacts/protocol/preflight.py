import subprocess as sp,json,tempfile,sys,shutil
from pathlib import Path
from cases import groups,fixture
from prepare import adapter
d=Path(sys.argv[1]).resolve()
out={}
for t in groups:
    out[t]={}
    for a in 'BH':
        with tempfile.TemporaryDirectory(dir=d) as temp:
            w=shutil.copytree(d/'assets'/a,Path(temp)/'repo')
            shutil.copytree(d/'seeds'/t,w,dirs_exist_ok=True)
            sp.run(['git','init','-q'],cwd=w,check=True)
            event=dict(hook_event_name='UserPromptSubmit',cwd=str(w),session_id='preflight',turn_id=t,prompt=fixture(t)[1])
            r=sp.check_output([sys.executable,'-B',adapter,'hook'],cwd=w,input=json.dumps(event),text=True)
            ctx=json.loads(r)['hookSpecificOutput']['additionalContext']
            assert ('Advisory reminders only.' in ctx)==(a=='H')
            assert ('Current locked routing index:' in ctx)==(a=='B')
            out[t][a]=dict(bytes=len(ctx.encode()),hint=ctx.partition('Advisory reminders only.')[2].strip())
    assert out[t]['H']['bytes']<out[t]['B']['bytes']
(d/'preflight.json').write_text(json.dumps(out,indent=2)+'\n')
