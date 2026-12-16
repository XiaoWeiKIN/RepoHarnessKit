"""Export private review diffs and seal their digests without copying private files into the repository."""
import difflib
import hashlib
import json
from pathlib import Path
import sys
import zipfile

here = Path(__file__).resolve().parent
root, local = map(Path,sys.argv[1:])
results={}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def collect(row):
    name=row["id"]
    task=name.split('-')[0]
    subject=root/name
    for filename in ["events","stderr"]:
        assert digest(subject/filename)==row[filename+"_sha256"]
    assert not (subject/"home/.codex/auth.json").is_symlink()
    patch=[]
    counts={"source":0,"tests":0}
    work=subject/"work"
    for file,hsh in row["changes"].items():
        a=root/task/file
        b=work/file
        assert (digest(b) if b.exists() else None)==hsh
        old=a.read_text().splitlines(keepends=True) if a.exists() else []
        new=b.read_text().splitlines(keepends=True) if b.exists() else []
        delta=list(difflib.unified_diff(old,new,'a/'+file if old else '/dev/null','b/'+file if new else '/dev/null'))
        counts["tests" if file.endswith("_test.go") else "source"]+=sum(
            line.startswith(('+','-')) for line in delta[2:])
        patch.extend(delta)
    payload=''.join(patch).encode()
    counts['diff_sha256']=hashlib.sha256(payload).hexdigest()
    return counts,payload

with zipfile.ZipFile(local/'gpt63-cross-module-diffs.zip','w',zipfile.ZIP_DEFLATED) as archive:
    for path in sorted((here/'observations').glob('*.json')):
        row=json.loads(path.read_text())
        counts,payload=collect(row)
        results[row["id"]]=counts
        archive.writestr(path.stem+'.diff',payload)
assert len(results)==12
(here/'review.json').write_text(json.dumps(results,indent=2)+'\n')
