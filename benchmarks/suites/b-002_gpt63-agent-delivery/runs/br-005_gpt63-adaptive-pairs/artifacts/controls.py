"""Run the same test command on unmodified tests, independent mutants and known-bad inputs."""
import json, shutil, tempfile
from pathlib import Path
from grade import MUTANTS, here, pkg, root, seed, test

with tempfile.TemporaryDirectory(dir=root) as tmp:
    project = shutil.copytree(seed, Path(tmp) / "controls")
    target = project / pkg / "policy.go"
    original = target.read_text()
    results = {"seed": test(project)}
    for key, (old, new) in MUTANTS.items():
        assert original.count(old) == 1
        target.write_text(original.replace(old, new))
        results[key] = test(project)
    target.write_text(original)
    for name in ("utf8", "service"):
        shutil.copyfile(here / "protocol" / (name + ".go"), target.parent / "holdout_test.go")
        results[name] = test(project)
    (here / "controls.json").write_text(json.dumps(results, indent=2) + "\n")
