"""Recheck completed work copies independently. Run with python3 -B grade.py DIR."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here / "protocol"))
from mutants import MUTANTS

root = Path(sys.argv[1]).resolve()
seed = root / "init/project"
pkg = Path("internal/policy")
out = here / "observations"
out.mkdir(exist_ok=True)


def files(path):
    return {p.relative_to(path): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (path / pkg).rglob("*.go")}


def go(path, *args):
    env = dict(os.environ, GOPROXY="off", GOCACHE=str(root / "cache"),
               GOTOOLCHAIN="local", GOWORK="off")
    result = subprocess.run(args, cwd=path, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors="backslashreplace", timeout=60)
    return {"exit": result.returncode, "output": result.stdout.replace(str(path), "<repo>")}


def test(path):
    return go(path, "go", "test", "-count=1", "./internal/policy")


def detected(result):
    return result["exit"] == 1 and "--- FAIL: Test" in result["output"]


def grade(trial, scratch):
    data = json.loads((trial / "raw.json").read_text())
    work = trial / "work"
    task = trial.name.split("-")[0]
    before, after = files(seed), files(work)
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    other = subprocess.check_output(
        ["git", "status", "--porcelain", "-uall", "--", ".", ":(exclude)internal/policy/*.go"],
        cwd=work, text=True).splitlines()
    data["other"] = other
    data["go_changes"] = {str(k): after.get(k) for k in changed}
    data["scope"] = bool(changed) and not other and all(
        k.parent == pkg and (task != "sampling" or k.name.endswith("_test.go")) for k in changed)
    data["format"] = go(work, "gofmt", "-l", *(str(k) for k in changed if k in after)) if changed else None
    data["submitted"] = test(work)
    # Preserve the tests as submitted and replace implementation with pristine code.
    shutil.copytree(seed, scratch)
    for k in changed:
        if k.name.endswith("_test.go"):
            if k in after:
                shutil.copyfile(work / k, scratch / k)
            else:
                (scratch / k).unlink()
    if task == "sampling":
        original = seed / pkg / "policy.go"
        data["mutants"] = {}
        for key, (old, new) in MUTANTS.items():
            assert original.read_text().count(old) == 1
            (scratch / pkg / "policy.go").write_text(original.read_text().replace(old, new))
            data["mutants"][key] = test(scratch)
        data["caught"] = sum(map(detected, data["mutants"].values()))
        quality = data["caught"] == len(MUTANTS)
    else:
        data["reverted"] = test(scratch)
        data["caught"] = int(detected(data["reverted"]))
        # Run hidden checks with original tests and the submitted implementation.
        shutil.rmtree(scratch / pkg)
        shutil.copytree(seed / pkg, scratch / pkg)
        for k in changed:
            if not k.name.endswith("_test.go"):
                if k in after:
                    shutil.copyfile(work / k, scratch / k)
                else:
                    (scratch / k).unlink()
        shutil.copyfile(here / "protocol" / (task + ".go"), scratch / pkg / "holdout_test.go")
        data["hidden"] = test(scratch)
        quality = data["caught"] == 1 and data["hidden"]["exit"] == 0
    data["accepted"] = bool(data["code"] == 0 and data["usage"] and data["scope"] and
                            data["format"]["exit"] == 0 and not data["format"]["output"] and
                            data["submitted"]["exit"] == 0 and quality)
    return data


if __name__ == "__main__":
    for raw in sorted(root.glob("*-?-?/raw.json")):
        destination = out / (raw.parent.name + ".json")
        if destination.exists():
            continue
        with tempfile.TemporaryDirectory(dir=root) as temp:
            row = grade(raw.parent, Path(temp) / "copy")
        print(row["id"], row["accepted"], row["caught"], flush=True)
        destination.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n")
