from pathlib import Path
import json,statistics
s=json.loads(Path('summary.json').read_text())
rows=s['rows']
for task in sorted({r['task'] for r in rows}):
 a,h=[next(r for r in rows if r['arm']==c and r['task']==task) for c in 'AH']
 print(task,a['tokens'],h['tokens'],round(h['tokens']/a['tokens']*100-100,2),sum(a['scores'].values()),sum(h['scores'].values()),len(a['scores']),a['seconds'],h['seconds'])
for c in 'AH':
 x=[r for r in rows if r['arm']==c]
 print(c,'duration median',statistics.median(r['seconds'] for r in x),'first',sum(r['first_tokens'] for r in x),'post',sum(r['tokens']-r['first_tokens'] for r in x))
print('adapted',list(json.load(open('adapters.json'))))
