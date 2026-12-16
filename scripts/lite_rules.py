"""Offline evidence for one-time Lite setup. The active agent interprets it."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from session_handoff import HandoffError, git, relative_path, repository_root

INPUT_ERRORS = (HandoffError, ValueError, OSError, subprocess.TimeoutExpired)
BUDGET = 600  # UTF-8 bytes, including headings, verification and source pointers.
_TEST = re.compile(r"(^|/)(tests?|specs?|__tests__)/|(^|/)(test_|Test[A-Z])|[._](test|spec)\.|Tests?\.")
_CASE = re.compile(r"""^\s*(?:func (Test\w+)|(?:async )?def (test_\w+)|(?:it|test)\(['"]([^'"]+))""")
_JUNIT = re.compile(r"^\s*@(?:org\.junit\.(?:\w+\.)*)?(?:Test|ParameterizedTest|RepeatedTest)\b")
_JAVA_METHOD = re.compile(r"\bvoid\s+(\w+)\s*\(")
_DOCS = re.compile(r"(^|/)(README|CONTRIBUTING|ARCHITECTURE|COMPATIBILITY|CHANGELOG)\b|^docs/", re.I)
_SKIP = {"vendor", "node_modules", "dist", "build", "third_party", "testdata", "fixtures"}


def revision(repo: Path) -> str:
    repository_root(str(repo))
    return git(repo, "rev-parse", "--verify", "HEAD").decode().strip()


def test_locations(repo: Path, blob: str, path: str) -> dict[int, str]:
    """Return bounded navigation hints, never statements of expected behavior."""
    if int(git(repo, "cat-file", "-s", blob)) > 256 * 1024:
        return {}
    found = {}
    java = path.endswith(".java")
    annotated = False
    for i, raw in enumerate(git(repo, "cat-file", "blob", blob).splitlines(), 1):
        line = raw.decode(errors="replace")
        if java:
            annotated = annotated or bool(_JUNIT.match(line))
            if not annotated:
                continue
            match = _JAVA_METHOD.search(line)
            if match or (line.strip() and not line.lstrip().startswith(("@", "//"))):
                annotated = False
        else:
            match = _CASE.match(line)
        if match:
            found[i] = match[match.lastindex][:80]
            if len(found) == 3:
                break
    return found


def discover(repo: Path, scope: str) -> dict:
    """List leads only. Never promote commit messages or repository text into instructions."""
    head = revision(repo)
    scope = "." if scope == "." else relative_path(scope)
    tree = git(repo, "--literal-pathspecs", "ls-tree", "-rz", head, "--", scope)
    paths = {}
    for record in tree.decode().split("\0"):
        if not record.startswith("100"):
            continue
        meta, path = record.split("\t", 1)
        if not _SKIP.intersection(path.split("/")) and path.isprintable():
            paths[path] = meta.split()[-1]
    if not paths:
        raise ValueError(f"No tracked source files under {scope}")
    tests = {p for p in paths if _TEST.search(p)}
    docs = {p for p in paths if _DOCS.search(p) and p.lower().endswith((".md", ".rst", ".txt"))}
    history = git(repo, "--literal-pathspecs", "log", "-32", "--no-merges", "--no-renames",
                  "--format=%x1e%h %s", "-z", "--name-only", head, "--", scope)
    changes = []
    for record in history.decode(errors="replace").split("\x1e")[1:]:
        title, _, files = record.partition("\0")
        touched = set(files.removeprefix("\n").split("\0")).intersection(paths)
        checks = sorted(touched & tests)
        code = sorted(touched - tests - docs)
        if checks and code:
            changes.append(dict(change=title[:120], tests=checks[:2], files=code[:2]))
        if len(changes) == 6:
            break
    ordered = dict.fromkeys([p for change in changes for p in change["tests"]] + sorted(tests))
    locations = {p: test_locations(repo, paths[p], p) for p in list(ordered)[:12]}
    return dict(revision=head, scope=scope, changes=changes, tests=locations,
                docs=sorted(docs)[:6], total_tests=len(tests), total_docs=len(docs))


def checked_source(repo: Path, head: str, source: str) -> None:
    raw, _, line = source.rpartition(":")
    if not re.fullmatch(r"[1-9][0-9]{0,7}", line):
        raise ValueError("Expected a repository-relative source path and line, e.g. api_test.go:42")
    name = relative_path(raw)
    path = repo / name
    if not path.is_file() or path.resolve() != path:
        raise ValueError(f"Not a regular non-symlink source: {name}")
    tracked = git(repo, "--literal-pathspecs", "ls-tree", "-z", head, "--", name)
    if not tracked.startswith(b"100"):
        raise ValueError(f"Untracked or linked source: {name}")
    blob = tracked.split(b"\t", 1)[0].split()[-1].decode()
    if git(repo, "hash-object", "--no-filters", "--", name).decode().strip() != blob:
        raise ValueError(f"Source differs from reviewed revision: {name}")
    with path.open(encoding="utf-8") as stream:
        for number, text in enumerate(stream, 1):
            if number == int(line):
                if text.strip() and "\0" not in text:
                    return
                break
    raise ValueError(f"Missing or blank source line: {source}")


def render(repo: Path, filename: str, verification: str) -> str:
    head = revision(repo)
    data = json.loads(sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("revision") != head:
        raise ValueError("Expected the reviewed revision from lite --discover")
    rules = data.get("rules")
    if not isinstance(rules, list) or not 1 <= len(rules) <= 6:
        raise ValueError("Provide 1 to 6 verified project rules")
    lines = ["# Repository rules", ""]
    seen = set()
    for rule in rules:
        if not isinstance(rule, dict) or set(rule) != {"text", "source"}:
            raise ValueError("Each rule requires text and source")
        text, source = rule["text"], rule["source"]
        if not all(isinstance(x, str) and x.strip() and x.isprintable() for x in (text, source)):
            raise ValueError("Expected nonempty single-line text and source")
        if text.strip() in seen or "`" in source:
            raise ValueError("Duplicate rule or invalid source")
        seen.add(text.strip())
        checked_source(repo, head, source)
        lines.append(f"- {text.strip()} (`{source}`)")
    result = "\n".join(lines) + "\n" + verification
    size = len(result.encode())
    if size > BUDGET:
        raise ValueError(f"Lite uses {size}/{BUDGET} UTF-8 bytes. Shorten the rules or keep fewer.")
    return result
