"""Separate, post-hoc smoke test. Reuse the original runner, prompt and Lite file."""
import sys,shutil
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'protocol'))
sys.argv[1]=str(here)
import run
assert run.digest(run.cli)=='3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56'
assert (here/'guidance/archive').read_bytes()==(here.parent/'guidance/archive').read_bytes()
shutil.copytree(here.parent/'cache',here/'cache')
run.run(('extra','archive',1,'H'))
