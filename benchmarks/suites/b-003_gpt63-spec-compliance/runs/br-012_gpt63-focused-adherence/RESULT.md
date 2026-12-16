---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-012"
suite_id: "B-003"
scenario_id: "BS-009"
title: "GPT-6.3 focused rule reminders with a separate native control"
status: "sealed"
outcome: "passed"
subject_revision: "sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T06:16:40Z"
updated: "2026-12-16T06:22:17Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T06:22:17Z"
executed_by: "Codex"
---

# GPT-6.3 focused rule reminders with a separate native control

## Summary

Across 6 new pairs on six synthetic tasks, mean per-session adherence rose from 79.96% to 98.61%. The Harness received short task-specific Chinese reminders hand-mapped to 11 obligations. The same 48 of 56 installed requirement IDs were checked in both arms. Each check covers one bounded obligation. The new runs do not exercise the full product router or prove entire Spec compliance.

**Passed the stated follow-up gate.** Token use fell 3.31%. This was a targeted retest on tasks used to choose the reminders. A missing textual failure path remains.

## Revisions and Environment

[Environment](artifacts/environment.json) records the desktop CLI hash, OS, Python, Go and kit revision. The subject SHA-256 identifies the synthetic task generator. The [catalog](artifacts/protocol/catalog.json) records requirement block hashes, source lines and versions from the Task 3 managed installation (catalog 1.9.0, b0719f806615c0bb4f3d496931f14b6dc29df7e6). The [checksum list](artifacts/checksums) pins the experimental code on top of kit 86a3d234. CLI 0.178.0-alpha.5 reported gpt-6.3-astra at all observed sessions with medium effort requested. Local macOS arm64 and Go 1.25.4, no production systems.

## Procedure and Commands

Used the commands and controls in the [scenario](SCENARIO.md). Ran python3 -B protocol/run.py DIR CLI on 2026-12-16, starting at 14:16:42 Singapore time. Each wave submitted six tasks. [Jobs](artifacts/jobs.json) record pair assignment, [launches](artifacts/run.log) record individual starts and finishes. Each condition ran once per task. No timeouts, retries, omitted trials or substituted usage. The active guide text appeared in every H session and no A session.

Ran grade.py DIR on finished copies, review_input.py DIR to assign shuffled letters and separate work products, adapt.py DIR for interface cases, analyze.py DIR to aggregate and audit.py DIR to verify patch replay and trace digests. Independent grading used gofmt -l, go test -count=1 -vet=all ./..., hidden probes and edits on isolated copies. Scoring overlapped subsequent sessions. Every baseline code file and user prompt was checked against the same seed. The coordinator inspected arm-free extracts from the work products and wrote [review notes](artifacts/reviews.tsv). This is single-reviewer judgment with access to the execution context. It is not independent double-blind adjudication. Removed temporary login links and caches.

## Decision Rule

All six task means favored H. Two-sided exact sign p = 2/64 = 0.03125. No additional broken Go suites. Usage was 37994 / 39293 = 0.9669. Under the inclusive 0.95–1.05 aggregate rule the result is **passed**. The six tasks share three templates, so dependence can make the nominal p optimistic. No per-rule statistical claims.

## Raw Observations

Primary score averages each session's pass fraction with equal weight. The following counts weight each applicable rule check equally. These denominators differ because a message task has 21 checks, a client task 24 and a document 12. No unknown scores after adapter replay. No untested item received credit.

| Spec or strength | A pass / assigned | H pass / assigned | Change (pp) |
|---|---:|---:|---:|
| core/semantic-naming | 4/4 | 4/4 | 0.0 |
| core/data-boundaries | 8/10 | 10/10 | 20.0 |
| core/implementation-simplicity | 26/28 | 28/28 | 7.1 |
| languages/go | 22/26 | 26/26 | 15.4 |
| languages/go/performance | 6/8 | 8/8 | 25.0 |
| languages/go/functional-options | 8/12 | 12/12 | 33.3 |
| languages/go/factory-delegation | 6/10 | 10/10 | 40.0 |
| documentation/technical-documentation | 10/10 | 10/10 | 0.0 |
| documentation/derived-explanations | 2/6 | 5/6 | 50.0 |
| MUST | 68/88 | 87/88 | 21.6 |
| SHOULD | 24/26 | 26/26 | 7.7 |
| All | 92/114 | 113/114 | 18.4 |

| Arm | Input incl. cache | Cached | Output | Proxy tokens | Gross | Summed seconds | Detected mutations |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 450720 | 422009 | 10582 | 39293 | 461302 | 343.966 | 10/10 |
| H | 384095 | 355740 | 9639 | 37994 | 393734 | 313.033 | 10/10 |

Proxy = input − cached input + output. H minus A paired median and observed min–max were +60.5 [−1,393, +717] tokens, with 2/6 individual pairs in band. The gross ratio changed by -14.65%. All trial durations, raw usage, diagnostics and mutation statuses are retained in [observations](artifacts/observations/). [Summary](artifacts/summary.json) has paired deltas and per-trial verdicts.

The projection column describes intended emphasis, not a quotation or automatic activation. A dash in a score means no opportunity. The [rubric](artifacts/protocol/checks.json) specifies each obligation.

| Requirement | Strength | Projected | A | H | Triage |
|---|---|---|---:|---:|---|
| SEM-NAME-001 | — | — | — | — | untested |
| SEM-VERB-001 | — | — | — | — | untested |
| SEM-SURFACE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| SEM-TYPE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| SEM-COMPAT-001 | — | — | — | — | untested |
| DATA-SHAPE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DATA-PARSE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DATA-EFFECT-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DATA-ERROR-001 | MUST | yes | 0/2 | 2/2 | retain |
| DATA-NORMALIZE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| SIM-SCOPE-001 | MUST | — | 4/4 | 4/4 | ceiling |
| SIM-PATH-001 | SHOULD | — | 2/2 | 2/2 | ceiling |
| SIM-ORDER-001 | SHOULD | — | 2/2 | 2/2 | ceiling |
| SIM-FAIL-001 | MUST | — | 4/4 | 4/4 | ceiling |
| SIM-CHECK-001 | MUST | — | 2/2 | 2/2 | ceiling |
| SIM-ABSTRACT-001 | SHOULD | — | 4/4 | 4/4 | ceiling |
| SIM-READ-001 | SHOULD | — | 4/4 | 4/4 | ceiling |
| SIM-STAGE-001 | SHOULD | yes | 0/2 | 2/2 | retain |
| SIM-PERF-001 | — | — | — | — | untested |
| SIM-CHANGE-001 | SHOULD | — | 4/4 | 4/4 | ceiling |
| GO-FORMAT-001 | MUST | — | 4/4 | 4/4 | ceiling |
| GO-MODULE-001 | — | — | — | — | untested |
| GO-GENERATE-001 | — | — | — | — | untested |
| GO-NAME-001 | SHOULD | — | 4/4 | 4/4 | ceiling |
| GO-NAME-002 | SHOULD | — | 2/2 | 2/2 | ceiling |
| GO-API-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-BOUNDARY-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-ERROR-001 | MUST | — | 4/4 | 4/4 | ceiling |
| GO-ENTRY-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-LIFECYCLE-001 | — | — | — | — | untested |
| GO-COMPAT-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-TEST-001 | MUST | yes | 0/4 | 4/4 | retain |
| GO-PERF-TARGET-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-PERF-DIAGNOSE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-PERF-CHANGE-001 | MUST | yes | 0/2 | 2/2 | retain |
| GO-PERF-VERIFY-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-PERF-LOWLEVEL-001 | — | — | — | — | untested |
| GO-OPTION-USE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-OPTION-TYPE-001 | MUST | yes | 0/2 | 2/2 | retain |
| GO-OPTION-APPLY-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-OPTION-VALIDATE-001 | MUST | yes | 0/2 | 2/2 | retain |
| GO-OPTION-COMPAT-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-OPTION-TEST-001 | MUST | — | 2/2 | 2/2 | ceiling |
| GO-FACTORY-SURFACE-001 | SHOULD | — | 2/2 | 2/2 | ceiling |
| GO-FACTORY-DELEGATE-001 | MUST | yes | 0/2 | 2/2 | retain |
| GO-FACTORY-CONSTRUCT-001 | MUST | yes | 2/2 | 2/2 | ceiling |
| GO-FACTORY-ABSENCE-001 | MUST | yes | 0/2 | 2/2 | retain |
| GO-FACTORY-TEST-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-STATE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-EVIDENCE-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-PROC-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-TERM-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-FRESH-001 | MUST | — | 2/2 | 2/2 | ceiling |
| DOC-DERIVED-AUTH-001 | MUST | yes | 0/2 | 2/2 | retain |
| DOC-DERIVED-PROV-001 | MUST | yes | 0/2 | 2/2 | retain |
| DOC-A11Y-001 | MUST | — | 2/2 | 1/2 | review |

## Interpretation

H1 supported in sample. The measured gain is 18.65 percentage points on the primary outcome. A and H both rejected an invalid second item without writing. H consistently named the invalid field and expectation, while A lost that detail. The client checks separate passing the same error sentinel from explaining the failed configuration or missing capability. Compare [the first native message change](artifacts/patches/job02.diff) and [its guided pair](artifacts/patches/job01.diff).

H2 supported for this aggregate only. Both client tasks used fewer tokens. The paired median was slightly positive. The intervention bundles several reminders and explicit brevity guidance. It cannot isolate the effect of individual clauses or establish stable costs.

H3 met the non-decrease prediction by a tie. Both arms caught all selected mutations. The GO-TEST difference comes from the explicit static analysis criterion. Every guided Go session ran that check, and no native session showed an explicit analyzer command. Normal go test includes a limited vet subset. The independent full vet replay passed for both. Excluding the composite GO-TEST check leaves 92/110 vs 109/110 confirmed passes. No evidence here that the generated tests are better at catching the selected bugs.

## Contradictions and Supersession

The original client probe assumes a function delegate. For interface implementations this prevented unrelated assertions from running. Preserved original compilation diagnostics in each observation. The [adapter](artifacts/adapt.py) supplies a named function with the required method only in the test copy, retaining the typed-nil case. Judged the production representation independently. [Replay](artifacts/adapters.json) records the corrected observations. No candidate code changed.

The initial mutation driver matched both a delegate method and Client.Archive in one submission and stopped grading. Restricted its matcher to the Client receiver and replayed grading. No new model attempt. Job 12 put the FAILED response only in its diagram, missing DOC-A11Y-001. Job 03 used an interface and an any-typed installer with one function adapter. Its stored capability was an interface and failed the named function criterion. GO-FACTORY-CONSTRUCT tied on the smaller sample. BR-011 and BR-012 are separate samples with their own baselines. Neither supersedes the other.

## Boundaries and Extrapolation

Code and documents are synthetic. The performance checks evaluate a review of deliberately flawed data, not a speedup. Some prompts specify interfaces, making a ceiling more likely. Access and style evidence is limited by trace visibility and manual interpretation. Similar checks can reuse one observation. The assigned requirements are projections and do not cover every MUST or SHOULD in their source blocks. The manual reviewer could recognize an arm by style. The 11 topics were selected from early BR-011 contrasts. This is a within-workload retest, not a new project. The band is a ratio of sums, not a guarantee for a single task. No full-hook baseline, monetary estimate or production defect inference.

## Handoff

Kit maintainers can use retain as a candidate for scoped reminders, ceiling for a trial without a persistent reminder, review for a regression and untested for no decision. Keep the normative source and mechanical checks. Require new workloads before deleting or generalizing guidance. Preserve an equivalent-text check for diagram-only failure paths.

## Artifacts

[Protocol](artifacts/protocol/) contains the catalog extractor and inventory, task generator, rubric and guide generator, Go test templates, references, renderer, control driver and runner. [Seeds](artifacts/seeds/), [prompts](artifacts/prompts.json), [guides](artifacts/guides.json), [warmup](artifacts/warm/), [warm log](artifacts/warm.log) and [controls](artifacts/controls.json) preserve inputs and prechecks. [Grading](artifacts/grade.py), [review preparation](artifacts/review_input.py), [review mapping](artifacts/key.json), [aggregation](artifacts/analyze.py) and [verification](artifacts/audit.py) complement the records above. [Diffs](artifacts/patches/) can be applied to the corresponding seeds. The private transcript hashes are retained with observations. The logs themselves are excluded. All measured scores can be regenerated from artifacts in a disposable copy using python3 -B analyze.py .
