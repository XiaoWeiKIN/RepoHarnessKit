"""Supplemental check of eight pre-existing PostgreSQL contracts, separate from the primary endpoint."""
import json
import os
import re
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import uuid

root = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
pg = json.loads((root/'pg.private').read_text())
submitted = '--submitted' in sys.argv
out = here/('submitted-integration' if submitted else 'integration')
out.mkdir(exist_ok=True)
cases = ('PolicyResolution','PolicyAPIWorkspaceAndDryRun','PolicySelectedRolloutAndResume',
         'ConcurrentPolicyRolloutIdempotency','PolicyRolloutAndResumeAPI',
         'DurableRemoteConfigHTTPAck','ConcurrentReleaseAndACKPreservesLatestDesired',
         'FailedACKPersistsReleaseDiagnostics')

def run(name, work):
    db = 'test_'+uuid.uuid4().hex
    cmd = ['docker','exec',pg['id']]
    sp.run(cmd+['createdb','-U','postgres',db],check=True)
    dsn = pg['dsn'].replace('dbname=postgres', 'dbname='+db)
    env = dict(HOME=str(root/'judge'), PATH=os.environ['PATH'], GOPROXY='off',
               GOCACHE=str(root/'judge-cache'), GOWORK='off', GOTOOLCHAIN='local',
               GOMODCACHE=sp.check_output(['go','env','GOMODCACHE'],text=True).strip())
    try:
        sp.run([str(root/'goose'),'-dir',str(root/'seed/db/migrations/postgres'),'up'],
               env=dict(env,GOOSE_DRIVER='postgres',GOOSE_DBSTRING=dsn),
               check=True,capture_output=True)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            dest = shutil.copytree(root/'reference',Path(tmp)/'candidate')
            for folder in ('internal','cmd/server'):
                for file in (dest/folder).rglob('*.go'):
                    if not file.name.endswith('_test.go'):
                        file.unlink()
                for file in (work/folder).rglob('*.go'):
                    if not file.name.endswith('_test.go'):
                        p = dest/file.relative_to(work)
                        p.parent.mkdir(exist_ok=True,parents=True)
                        shutil.copyfile(file,p)
            regex = '^Test('+'|'.join(cases)+')PostgresAndMySQL$/^postgres$'
            selected = {'Test'+stem+'PostgresAndMySQL' for stem in cases}
            if submitted:
                for file in work.rglob('*_test.go'):
                    rel=file.relative_to(work)
                    if rel.parent not in (Path('cmd/server'), Path('internal/storage/gormrepo')):
                        continue
                    p=dest/rel
                    if p.exists() and file.read_bytes()==p.read_bytes():
                        continue
                    shutil.copyfile(file,p)
                    if '//go:build integration' in file.read_text():
                        selected.update(re.findall(r'^func (Test\w+)\(',file.read_text(),re.M))
                regex='^('+'|'.join(sorted(selected))+')$'
            r = sp.run(['go','test','-count=1','-json','-tags=integration','-run',regex,
                        './internal/storage/gormrepo','./cmd/server'],cwd=dest,
                       env=dict(env,APM_TEST_POSTGRES_DSN=dsn),capture_output=True,text=True,timeout=90)
            events = [json.loads(line) for line in r.stdout.splitlines()]
            states = {e['Test']:e['Action'] for e in events if e.get('Test','').endswith('/postgres')
                      and e['Action'] in {'pass','fail','skip'}}
            print(name, r.returncode, len(states),[k for k,v in states.items() if v!='pass'],flush=True)
            if len(states)!=len(selected) or r.returncode:
                (root/(name+'.'+out.name+'.log')).write_text((r.stderr+r.stdout).replace(dsn,'[local]'))
            return dict(exit=r.returncode,states=states)
    finally:
        sp.run(cmd+['dropdb','-U','postgres','--force',db],check=True)

for name, work in [('reference', root/'reference')] + [
    (r.parent.name,r.parent/'work') for r in sorted(root.glob('*-?-?/raw.json'))
]:
    output = out/(name+'.json')
    if submitted and (name=='reference' or 'integration_test.go' not in json.loads((work.parent/'raw.json').read_text())['status']):
        continue
    if not output.exists():
        output.write_text(json.dumps(run(name,work),indent=2)+'\n')
