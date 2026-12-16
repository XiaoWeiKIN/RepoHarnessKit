import sys,json,shutil
from pathlib import Path
out=Path(sys.argv[1])
def read(n):return json.loads(Path(n).read_text())
data=dict(s=read('summary.json'),sens=read('sensitivity.json'),inputs={'B · Lite':Path('lite.txt').read_text(),'C / D · 项目约定':Path('project.txt').read_text(),**{'D · '+p.stem:p.read_text() for p in sorted(Path('examples').glob('*.txt'))}})
(out/'dskit.html').write_text(Path('report.html').read_text().replace('__PAYLOAD__',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')))
shutil.copyfile('rules.csv',out/'dskit.csv')
