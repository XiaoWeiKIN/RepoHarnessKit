"""Create and remove one local throwaway database for coordinator checks."""
import json, secrets, subprocess as sp, sys, time
from pathlib import Path
root=Path(sys.argv[1])
meta=root/'pg.private'
image='sha256:aa01b97f2f0d3af4241d251d8cdc6cce2cf8f95809f0e9d32088620d02606ab9'
def docker(*args,sql=None):
    return sp.check_output(['docker', *args],input=sql,text=True).strip()

if sys.argv[2]=='stop':
    ident=json.loads(meta.read_text())['id']
    assert docker('inspect','--format','{{index .Config.Labels "benchmark"}}',ident)=='rhk-round2'
    docker('rm','-f',ident)
    meta.unlink()
else:
    assert not meta.exists()
    secret=secrets.token_hex(22)
    ident=docker('run','--pull=never','--rm','-d','--label','benchmark=rhk-round2','--tmpfs','/var/lib/postgresql/data',
                 '-e','POSTGRES_PASSWORD='+secret,'-p','127.0.0.1::5432',image)
    try:
        port=docker('port',ident,'5432/tcp').split(':')[-1]
        for _ in range(60):
            if sp.run(['docker','exec',ident,'pg_isready','-h','127.0.0.1','-U','postgres'],stdout=sp.DEVNULL).returncode==0:
                break
            time.sleep(.5)
        dsn=f'host=127.0.0.1 port={port} user=postgres password={secret} dbname=postgres sslmode=disable'
        import os
        sp.run([str(root/'goose'),'-dir',str(root/'seed/db/migrations/postgres'),'up'],env=dict(os.environ,GOOSE_DRIVER='postgres',GOOSE_DBSTRING=dsn),check=True)
        print(docker('exec',ident,'psql','-U','postgres','-Atc','show server_version'))
        meta.write_text(json.dumps(dict(id=ident,dsn=f'host=127.0.0.1 port={port} user=postgres password={secret} dbname=postgres sslmode=disable')))
        meta.chmod(0o600)
    except BaseException:
        docker('rm','-f',ident)
        raise
