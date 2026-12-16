---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-010"
suite_id: "B-003"
title: "Native vs installed adaptive Router before and after focused reminders"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Native vs installed adaptive Router before and after focused reminders

## Question and Hypothesis

Does the installed Core 1.7.0 deliver the intended requirements and improve task adherence relative to native GPT-6.3 within a ±5% total token band? H1 predicts higher mean per-task pass fractions than A (tie or lower refutes). H2 predicts H/A token ratio 0.95 through 1.05 inclusive (outside refutes). H3 predicts lower total token use than B (tie or higher refutes). H4 predicts all H turns receive the expected advisory text in the actual transcript (any absence refutes). The BR-012 hand-written guidance and Hook-only smoke test are prior observations. No new task or transfer claim.

## Subject, Control, and Variants

A is a clean task project. B adds the installed adaptive Core 1.6.3 workflow from 86a3d234. H adds the same project workflow upgraded with candidate 0.16.0 (Core 1.7.0). Use Task 3 project copies from BR-007 with the unchanged Codex adapter and associated AGENTS.md, docs and support files. Copy no APM implementation or prior working Git state. Inventory must match between B and H except the Core router and harness manifest. No synthetic prompt or AGENTS override. The H/A contrast measures the full intervention. H/B isolates the installed update subject to stochastic behavior.

## Variables

Identical task seed, user text, model, reasoning, grade and runtime limits. Use real trusted project hooks with a dedicated writable turn-state directory for B and H. No forced governance mode or Spec selection. Preserve promotion, retries and generated verification commands. Distinguish prompt injection from activation and checked outcome. Do not count coordinator grading as agent action.

## Dataset and Traffic Model

Reuse BR-012's six tasks, two variants per family, one fresh session per arm per task. Three families cover Go message handling, configurable client delegates, and a performance review with an operational diagram. Six matched triples, 18 sessions. Limit expensive real workflow calls to one pass, with no replacements or selective reruns. The two variants per family are correlated.

## Environment and Isolation

Same CLI SHA-256 as BR-012, gpt-6.3-astra medium, Darwin arm64 Go 1.25.4 and Python 3.10.4. New private homes, warm cloned build caches, offline Go, workspace-write. Six sessions per wave, 480 seconds each. Shared host contention, model variance and prompt caching remain uncontrolled.

## Procedure and Commands

Use private DIR with copies of both installed projects. Run python3 -B protocol/prepare.py DIR OLD NEW, cases.py DIR and preflight.py DIR. Confirm reviewed hook, adapter and both router hashes. Validate installed workflows using matching releases. Compare scenario inputs and controls with BR-012. Warm offline cache using the warm package and run control.py DIR, requiring both correct variants and precise error mutation detection. Freeze checksums before python3 -B protocol/run.py DIR CLI. Rotate all six submission orders over three waves of two simultaneous triples. Time from CLI start through exit including actual hook execution, excluding common staging, warmup and coordinator replay. Retain every attempted job.

## Metrics and Correctness Checks

Same 48 named checks and blinded artifact review criteria as BS-009. Grading uses gofmt, go test -vet=all -count=1, hidden API probes and agent test replays against the same five mutation types. Adapt interface-based test wiring without changing candidate implementation or criteria. Report pass / assigned, separate unknowns, MUST and SHOULD, and mean per-session rates as primary. Missing work is a failed delivery. Keep timeouts as incomplete, report partial grading separately. Inspect CLI records for actual model, hook context, activation, verification, handoff and retry indicators. Count input minus cached input plus output on completed turns. Include gross, cache, paired medians and ranges, ratios of sums and per-task budget hits. No estimated tokens for incomplete sessions.

## Decision Rule

Require six valid, complete triples with usable token records, source isolation and verified native/installed separation. Relative to A, require higher H adherence and two-sided exact sign p ≤ 0.05 on six per-task differences ignoring ties, no additional broken Go suites, confirmed H4 and H/A proxy within [0.95,1.05]. Fail outside the band, with additional broken suites, supported quality worsening, or failed H4. Otherwise inconclusive. Missing triples make the gate inconclusive. Infrastructure failure is errored. H/B contrasts are descriptive. No per-rule significance. Report incomplete work without calling it a completed negative test.

## Evidence Requirements

Frozen list SHA-256 fe8ed558f62c19b4aca44d993cea78f668c7bce590e67e0c6516c8357c2dca9e. Preserve workflow inventory, changed router bytes, commands, prompts, probes, seeds, transcript and output hashes, sanitized trigger diagnostics, session usage, changes, scoring code, reviewer notes and per-rule rates. Distinguish rollout evidence from rule adjudication.

## Safety, Cleanup, and Recovery

Local test copies only. Vet all hook commands against reviewed assets before invocation. No remote project, service or production change. Remove temporary credential links and caches. Keep private event logs out of evidence. Stop on unsafe effects, access or model failures.

## Boundaries and Extrapolation

This validates two concrete adaptive workflow versions on previously used synthetic tasks. One sample per condition per task cannot establish a stable token bound, general compliance, cost per subscription, or behavior on unseen work. A pass on a single observable does not certify a whole requirement.
