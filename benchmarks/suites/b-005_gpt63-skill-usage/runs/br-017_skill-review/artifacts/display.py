from pathlib import Path
import sys,json,shutil
sys.path.insert(0,'protocol')
from tasks import tasks
def read(f):return json.loads(Path(f).read_text())
out=Path(sys.argv[1])
s=read('summary.json')
data=dict(s=s,sizes=read('sizes.json')['rows'],key=read('key.json'),jobs=read('jobs.json'),tasks=tasks,answers={j:json.loads(read('answers/'+j+'.json')['text']) for j,t,v,a in read('jobs.json')})
(out/'skill-review.html').write_text(Path('template.html').read_text().replace('__DATA__', json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')))
shutil.copyfile('decisions.csv',out/'skill-review.csv')
