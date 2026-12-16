"""Extract supplemental timing and routing diagnostics without storing private traces."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
result = {}
for raw in sorted(root.glob("*-?-?/raw.json")):
    trial = raw.parent
    log, = (trial / "home/.codex").glob("sessions/**/*.jsonl")
    items = []
    for line in log.read_text().splitlines():
        if not line.endswith("}"): continue
        event = json.loads(line)
        p = event["payload"]
        if event["type"] == "event_msg" and p["type"] == "item_completed":
            items.append((p["completed_at_ms"], p["item"]))
    origin = next(t for t, i in items if i["type"] == "UserMessage")
    edits = [t for t, i in items if i["type"] == "FileChange" and i["status"] == "completed"]
    retry = [t for t, i in items if i["type"] == "HookPrompt" and
             any("ROUTER_HANDOFF_INCOMPLETE" in f["text"] for f in i["fragments"])]
    commands = [(t, i["command"][-1], i["exit_code"]) for t, i in items if i["type"] == "CommandExecution"]
    routers = [(t, op, code) for t, cmd, code in commands
               for op in re.findall(r"spec_router\.py\s+([a-z]+)", cmd)]
    states = [json.loads(f.read_text()) for f in (trial / "work/.git/repo-foundry").glob("spec-activation-v2/*.json")]
    active = (states[0]["activation"] or {}) if states else {}
    capsule = active.get("capsule", {})
    stream=(trial/"events").read_text()
    result[trial.name] = {
        "sandbox_bind_failure": "bind: operation not permitted" in stream,
        "doc_path_in_command": any("docs/architecture" in c for _,c,_ in commands),
        "workflow_mention": any("engineering-specs" in c for _,c,_ in commands),
        "budget_failure": "ROUTER_CONTEXT_BUDGET_EXCEEDED" in stream,
        "capacity_events": (trial/"events").read_text().count("Selected model is at capacity"),
        "capsule_bytes": capsule.get("bytes"),
        "capsule_budget": capsule.get("budget_bytes"),
        "budget_error_count": (trial/"events").read_text().count("ROUTER_CONTEXT_BUDGET_EXCEEDED: capsule is"),
        "first_file_change_s": (edits[0]-origin)/1000 if edits else None,
        "router_commands": [[round((t-origin)/1000,3), op, code] for t, op, code in routers],
        "go_test_commands": [[round((t-origin)/1000,3), code] for t, cmd, code in commands
                             if "go test" in cmd],
        "handoff_retries": len(retry),
        "pretool_blocks": (trial / "stderr").read_text().count("blocked by PreToolUse hook"),
        "direct": [r["id"] for r in active.get("direct_requirements",[])],
        "resolved": [r["id"] for r in active.get("resolved_requirements",[])],
        "edits_after_handoff_retry": sum(t > retry[0] for t in edits) if retry else 0,
    }
Path(__file__).with_name("diagnostics.json").write_text(json.dumps(result, indent=2)+"\n")
