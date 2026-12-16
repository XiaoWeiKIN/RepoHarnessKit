"""No model calls. Never pass grader data to either retrieval function."""
import json,sys
from pathlib import Path
import legacy,portable
from broker import verify
root=Path(sys.argv[1]).resolve()
tasks=json.loads(Path(__file__).with_name('tasks.json').read_text())
results={}
for task,q in tasks.items():
    work=root/task
    try:
        legacy.retrieve(work,q)
        status='ok'
    except (ValueError,FileNotFoundError) as e:
        status=f'{type(e).__name__}: {e}'
    plan=portable.discover(work,q)
    signal=verify(root,work,work,plan)
    results[task]=dict(legacy=status,portable=plan,pretest=signal)
    print(task,status,[s['name'] for s in plan['tests']],signal['ok'],flush=True)
(root/'transfer.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
