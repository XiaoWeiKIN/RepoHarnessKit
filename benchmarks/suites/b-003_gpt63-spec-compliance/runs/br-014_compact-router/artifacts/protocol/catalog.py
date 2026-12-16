from pathlib import Path
import json,hashlib,sys
def generate(path):
    data=json.loads((path/'requirements.json').read_text())
    assert data['catalog']['resolved_revision']=='b0719f806615c0bb4f3d496931f14b6dc29df7e6'
    rules={}
    for spec in data['specs']:
        text=(path/spec['path'].split('/managed/')[1]).read_bytes()
        for r in spec['requirements']:
            b=text[r['start_byte']:r['end_byte']]
            assert hashlib.sha256(b).hexdigest()==r['sha256']
            rules[r['id']]=dict(spec=spec['id'],version=spec['version'],title=r['title'],digest=r['sha256'],source=spec['path'],line=text[:r['start_byte']].count(b'\n')+1)
    assert len(rules)==56
    return dict(catalog=data['catalog'],rules=rules)
if __name__=='__main__':
    (Path(__file__).parent/'catalog.json').write_text(json.dumps(generate(Path(sys.argv[1])),indent=2)+'\n')
