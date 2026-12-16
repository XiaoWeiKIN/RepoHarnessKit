import csv,json,sys
from pathlib import Path
s=json.loads(Path('summary.json').read_text())
with Path(sys.argv[1]).open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Spec','Requirement','级别','抽测判据','每组分母','原生通过','Lite 通过','原生未通过任务','Lite 未通过任务'])
 for i,x in s['rules'].items():
    w.writerow([x['spec'],i,x.get('level',''),x.get('criterion','未测'),x['A']['n'],x['A']['p'],x['H']['p'],*[' '.join(r['task'] for r in s['rows'] if r['arm']==a and r['scores'].get(i)==False) for a in 'AH']])
