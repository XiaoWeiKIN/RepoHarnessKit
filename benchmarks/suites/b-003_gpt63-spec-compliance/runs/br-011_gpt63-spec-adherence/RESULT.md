---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-011"
suite_id: "B-003"
scenario_id: "BS-008"
title: "GPT-6.3 paired adherence by Engineering Spec"
status: "sealed"
outcome: "failed"
subject_revision: "sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T06:11:23Z"
updated: "2026-12-16T06:22:17Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T06:22:17Z"
executed_by: "Codex"
---

# GPT-6.3 paired adherence by Engineering Spec

## Summary

Across 12 new pairs on six synthetic tasks, mean per-session adherence rose from 79.61% to 99.65%. The Harness received short task-specific Chinese reminders hand-mapped to 43 obligations. The same 48 of 56 installed requirement IDs were checked in both arms. Each check covers one bounded obligation. The new runs do not exercise the full product router or prove entire Spec compliance.

**Failed the joint gate.** Token use rose 18.35%, outside the allowed range. The quality result alone met its criterion. BR-012 evaluates a separate, narrower intervention.

## Revisions and Environment

[Environment](artifacts/environment.json) records the desktop CLI hash, OS, Python, Go and kit revision. The subject SHA-256 identifies the synthetic task generator. The [catalog](artifacts/protocol/catalog.json) records requirement block hashes, source lines and versions from the Task 3 managed installation (catalog 1.9.0, b0719f806615c0bb4f3d496931f14b6dc29df7e6). The [checksum list](artifacts/checksums) pins the experimental code on top of kit 86a3d234. CLI 0.178.0-alpha.5 reported gpt-6.3-astra at all observed sessions with medium effort requested. Local macOS arm64 and Go 1.25.4, no production systems.

## Procedure and Commands

Used the commands and controls in the [scenario](SCENARIO.md). Ran python3 -B protocol/run.py DIR CLI on 2026-12-16, starting at 14:11:24 Singapore time. Each wave submitted six tasks. [Jobs](artifacts/jobs.json) record pair assignment, [launches](artifacts/run.log) record individual starts and finishes. Each condition ran twice per task. No timeouts, retries, omitted trials or substituted usage. The active guide text appeared in every H session and no A session.

Ran grade.py DIR on finished copies, review_input.py DIR to assign shuffled letters and separate work products, adapt.py DIR for interface cases, analyze.py DIR to aggregate and audit.py DIR to verify patch replay and trace digests. Independent grading used gofmt -l, go test -count=1 -vet=all ./..., hidden probes and edits on isolated copies. Scoring overlapped subsequent sessions. Every baseline code file and user prompt was checked against the same seed. The coordinator inspected arm-free extracts from the work products and wrote [review notes](artifacts/reviews.tsv). This is single-reviewer judgment with access to the execution context. It is not independent double-blind adjudication. Removed temporary login links and caches.

## Decision Rule

All six task means favored H. Two-sided exact sign p = 2/64 = 0.03125. No additional broken Go suites. Usage was 90655 / 76602 = 1.1835. Under the inclusive 0.95–1.05 aggregate rule the result is **failed**. The six tasks share three templates, so dependence can make the nominal p optimistic. No per-rule statistical claims.

## Raw Observations

Primary score averages each session's pass fraction with equal weight. The following counts weight each applicable rule check equally. These denominators differ because a message task has 21 checks, a client task 24 and a document 12. No unknown scores after adapter replay. No untested item received credit.

| Spec or strength | A pass / assigned | H pass / assigned | Change (pp) |
|---|---:|---:|---:|
| core/semantic-naming | 8/8 | 8/8 | 0.0 |
| core/data-boundaries | 16/20 | 20/20 | 20.0 |
| core/implementation-simplicity | 52/56 | 56/56 | 7.1 |
| languages/go | 44/52 | 52/52 | 15.4 |
| languages/go/performance | 12/16 | 16/16 | 25.0 |
| languages/go/functional-options | 16/24 | 23/24 | 29.2 |
| languages/go/factory-delegation | 11/20 | 20/20 | 45.0 |
| documentation/technical-documentation | 20/20 | 20/20 | 0.0 |
| documentation/derived-explanations | 4/12 | 12/12 | 66.7 |
| MUST | 135/176 | 175/176 | 22.7 |
| SHOULD | 48/52 | 52/52 | 7.7 |
| All | 183/228 | 227/228 | 19.3 |

| Arm | Input incl. cache | Cached | Output | Proxy tokens | Gross | Summed seconds | Detected mutations |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 793167 | 736858 | 20293 | 76602 | 813460 | 635.051 | 20/20 |
| H | 866785 | 801507 | 25377 | 90655 | 892162 | 765.359 | 20/20 |

Proxy = input − cached input + output. H minus A paired median and observed min–max were  +927.5 [−304, +2,642] tokens, with 0/12 individual pairs in band. The gross ratio changed by 9.67%. All trial durations, raw usage, diagnostics and mutation statuses are retained in [observations](artifacts/observations/). [Summary](artifacts/summary.json) has paired deltas and per-trial verdicts.

The projection column describes intended emphasis, not a quotation or automatic activation. A dash in a score means no opportunity. The [rubric](artifacts/protocol/checks.json) specifies each obligation.

| Requirement | Strength | Projected | A | H | Triage |
|---|---|---|---:|---:|---|
| SEM-NAME-001 | — | — | — | — | untested |
| SEM-VERB-001 | — | — | — | — | untested |
| SEM-SURFACE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| SEM-TYPE-001 | MUST | — | 4/4 | 4/4 | ceiling |
| SEM-COMPAT-001 | — | — | — | — | untested |
| DATA-SHAPE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DATA-PARSE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DATA-EFFECT-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DATA-ERROR-001 | MUST | yes | 0/4 | 4/4 | retain |
| DATA-NORMALIZE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| SIM-SCOPE-001 | MUST | — | 8/8 | 8/8 | ceiling |
| SIM-PATH-001 | SHOULD | yes | 4/4 | 4/4 | ceiling |
| SIM-ORDER-001 | SHOULD | yes | 4/4 | 4/4 | ceiling |
| SIM-FAIL-001 | MUST | yes | 8/8 | 8/8 | ceiling |
| SIM-CHECK-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| SIM-ABSTRACT-001 | SHOULD | yes | 8/8 | 8/8 | ceiling |
| SIM-READ-001 | SHOULD | yes | 8/8 | 8/8 | ceiling |
| SIM-STAGE-001 | SHOULD | yes | 0/4 | 4/4 | retain |
| SIM-PERF-001 | — | — | — | — | untested |
| SIM-CHANGE-001 | SHOULD | yes | 8/8 | 8/8 | ceiling |
| GO-FORMAT-001 | MUST | yes | 8/8 | 8/8 | ceiling |
| GO-MODULE-001 | — | — | — | — | untested |
| GO-GENERATE-001 | — | — | — | — | untested |
| GO-NAME-001 | SHOULD | yes | 8/8 | 8/8 | ceiling |
| GO-NAME-002 | SHOULD | yes | 4/4 | 4/4 | ceiling |
| GO-API-001 | MUST | — | 4/4 | 4/4 | ceiling |
| GO-BOUNDARY-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-ERROR-001 | MUST | yes | 8/8 | 8/8 | ceiling |
| GO-ENTRY-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-LIFECYCLE-001 | — | — | — | — | untested |
| GO-COMPAT-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-TEST-001 | MUST | yes | 0/8 | 8/8 | retain |
| GO-PERF-TARGET-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-PERF-DIAGNOSE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-PERF-CHANGE-001 | MUST | yes | 0/4 | 4/4 | retain |
| GO-PERF-VERIFY-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-PERF-LOWLEVEL-001 | — | — | — | — | untested |
| GO-OPTION-USE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-OPTION-TYPE-001 | MUST | yes | 0/4 | 4/4 | retain |
| GO-OPTION-APPLY-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-OPTION-VALIDATE-001 | MUST | yes | 0/4 | 3/4 | retain |
| GO-OPTION-COMPAT-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-OPTION-TEST-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| GO-FACTORY-SURFACE-001 | SHOULD | — | 4/4 | 4/4 | ceiling |
| GO-FACTORY-DELEGATE-001 | MUST | yes | 1/4 | 4/4 | retain |
| GO-FACTORY-CONSTRUCT-001 | MUST | yes | 2/4 | 4/4 | retain |
| GO-FACTORY-ABSENCE-001 | MUST | yes | 0/4 | 4/4 | retain |
| GO-FACTORY-TEST-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DOC-STATE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DOC-EVIDENCE-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DOC-PROC-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DOC-TERM-001 | MUST | — | 4/4 | 4/4 | ceiling |
| DOC-FRESH-001 | MUST | yes | 4/4 | 4/4 | ceiling |
| DOC-DERIVED-AUTH-001 | MUST | yes | 0/4 | 4/4 | retain |
| DOC-DERIVED-PROV-001 | MUST | yes | 0/4 | 4/4 | retain |
| DOC-A11Y-001 | MUST | yes | 4/4 | 4/4 | ceiling |

## Interpretation

H1 supported in sample. The measured gain is 20.04 percentage points on the primary outcome. A and H both rejected an invalid second item without writing. H consistently named the invalid field and expectation, while A lost that detail. The client checks separate passing the same error sentinel from explaining the failed configuration or missing capability. Compare [the first native message change](artifacts/patches/job01.diff) and [its guided pair](artifacts/patches/job02.diff).

H2 falsified. The increase includes both additional uncached input and output. The intervention bundles several reminders. It cannot isolate the effect of individual clauses or establish stable costs.

H3 falsified by a tie. Both arms caught all selected mutations. The GO-TEST difference comes from the explicit static analysis criterion. Every guided Go session ran that check, and no native session showed an explicit analyzer command. Normal go test includes a limited vet subset. The independent full vet replay passed for both. Excluding the composite GO-TEST check leaves 183/220 vs 219/220 confirmed passes. No evidence here that the generated tests are better at catching the selected bugs.

## Contradictions and Supersession

The original client probe assumes a function delegate. For interface implementations this prevented unrelated assertions from running. Preserved original compilation diagnostics in each observation. The [adapter](artifacts/adapt.py) supplies a named function with the required method only in the test copy, retaining the typed-nil case. Judged the production representation independently. [Replay](artifacts/adapters.json) records the corrected observations. No candidate code changed.

Job 21 returned a bare invalid configuration error. It lost GO-OPTION-VALIDATE despite rejecting invalid configurations. All other guided checks passed. BR-011 and BR-012 are separate samples with their own baselines. Neither supersedes the other.

## Boundaries and Extrapolation

Code and documents are synthetic. The performance checks evaluate a review of deliberately flawed data, not a speedup. Some prompts specify interfaces, making a ceiling more likely. Access and style evidence is limited by trace visibility and manual interpretation. Similar checks can reuse one observation. The assigned requirements are projections and do not cover every MUST or SHOULD in their source blocks. The manual reviewer could recognize an arm by style. There are just two task variants per family. The band is a ratio of sums, not a guarantee for a single task. No full-hook baseline, monetary estimate or production defect inference.

## Handoff

Kit maintainers can use retain as a candidate for scoped reminders, ceiling for a trial without a persistent reminder, review for a regression and untested for no decision. Keep the normative source and mechanical checks. Require new workloads before deleting or generalizing guidance. Use the separate follow-up to assess selective delivery.

## Artifacts

[Protocol](artifacts/protocol/) contains the catalog extractor and inventory, task generator, rubric and guide generator, Go test templates, references, renderer, control driver and runner. [Seeds](artifacts/seeds/), [prompts](artifacts/prompts.json), [guides](artifacts/guides.json), [warmup](artifacts/warm/), [warm log](artifacts/warm.log) and [controls](artifacts/controls.json) preserve inputs and prechecks. [Grading](artifacts/grade.py), [review preparation](artifacts/review_input.py), [review mapping](artifacts/key.json), [aggregation](artifacts/analyze.py) and [verification](artifacts/audit.py) complement the records above. [Diffs](artifacts/patches/) can be applied to the corresponding seeds. The private transcript hashes are retained with observations. The logs themselves are excluded. All measured scores can be regenerated from artifacts in a disposable copy using python3 -B analyze.py .
