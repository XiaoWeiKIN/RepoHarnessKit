---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-013"
suite_id: "B-003"
scenario_id: "BS-010"
title: "GPT-6.3 installed Router and native delivery"
status: "sealed"
outcome: "failed"
subject_revision: "sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08"
harness_revision: "sha256:de6c4c3dc805bbabeeb2b457235cf54344dc10e917a759dd49612c0f70f5f433"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T06:44:28Z"
updated: "2026-12-16T06:54:57Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T06:54:57Z"
executed_by: "Codex"
---

# GPT-6.3 installed Router and native delivery

## Summary

**Failed the joint gate.** All 18 GPT-6.3 Astra sessions completed. Core 1.7.0 passed 114/114 sampled checks, compared with 113/114 for 1.6.3 and 91/114 for native. The new workflow consumed 216,386 proxy tokens versus 39,861 native, or 5.43×. It missed the ±5% band on every task.

The six new entry views were delivered. Their first-response cost fell 13.11% against the previous workflow. End-to-end usage fell 3.67% in aggregate, with three wins and three losses. All twelve installed turns promoted to Governed. The BR-012 isolated reminder result does not extend to this installed workflow.

## Revisions and Environment

The [environment](artifacts/environment.json) pins the desktop Codex CLI, Go and macOS versions, catalog fixture and both Core hashes. The [workflow inventory](artifacts/inventory.json) covers the installed files. Old B is 0.15.5 / Core 1.6.3 from Git 86a3d234. New H is the uncommitted 0.16.0 / Core 1.7.0 [candidate](artifacts/candidate_router.py). Only the Core router and versioned harness manifest differ between B and H. Both use adaptive governance, Codex adapter 2.4.5 and the same 1.9.0 managed catalog. A contains the task files alone. No arm received a synthetic AGENTS.md replacement. The subject hash is that of protocol/cases.py.

## Procedure and Commands

Prepared private local copies per [scenario](SCENARIO.md) with the Task 3 workflow files. Ran python3 -B protocol/prepare.py DIR OLD NEW and protocol/cases.py DIR. Matched installed adapter and hook hashes to the reviewed source before invoking project hooks. The new CLI initially flagged the old router as a different template. Each matching CLI then returned zero errors and six fixture warnings for preserved customizations and bootstrap markers. Warmed the offline Go cache. Ran protocol/control.py DIR and protocol/preflight.py DIR to check the judge and both hook views. All four correct reference implementations passed. All four error-identity mutations failed only the intended check.

Ran python3 -B protocol/run.py DIR CLI. Six unique tasks, one fresh session in each arm per task. [Ordered jobs](artifacts/jobs.json) rotated order in three waves beginning 14:44:30, 14:47:09 and 14:50:12 Singapore time on 2026-12-16. The [execution log](artifacts/run.log) retains individual times. Workspace-write remained active, with trust enabled per invocation for the vetted hooks only in the installed arms. Timing includes all CLI and hook work, excluding common staging and independent grading. No reruns or dropped samples.

From the private run root, ran grade.py DIR, review_input.py DIR, adapt.py DIR, diagnostics.py DIR and workflow.py DIR against completed work products. Replayed gofmt, go test -count=1 -vet=all ./..., hidden Go probes and test mutations on copies. Used shuffled letter-only views for manual scoring of code and document obligations. Recorded the [review](artifacts/reviews.tsv) separately from the [mapping](artifacts/key.json). Used analyze.py DIR, crosscheck.py DIR and audit.py DIR to reproduce the aggregates, reconcile usage and replay diffs. Some grading overlapped later launches. Deleted transient credential links and build caches.

## Decision Rule

Six complete triples had matching models, raw usage, reviewed code and verified input separation. All H sessions included the precise task reminder text and all B sessions included the full routing index. H passed more checks than A on each task. The two-sided exact sign probability on six task-level rate differences was 2/64 = 0.03125. All submitted Go suites passed independent replay. The aggregate H/A ratio 216,386 / 39,861 = 5.4285 lies outside [0.95, 1.05]. This budget failure alone determines the outcome. The sign probability is nominal given the three related templates.

## Raw Observations

A is native, B is installed Core 1.6.3, H is installed Core 1.7.0. The primary adherence score weights each task equally. Rule counts weight each assigned observation equally. All 48 distinct criteria have results where assigned. Eight other catalog IDs were outside coverage.

| Metric | A | B | H |
|---|---:|---:|---:|
| Mean task adherence | 79.27% | 98.61% | 100.00% |
| Passed / assigned | 91/114 | 113/114 | 114/114 |
| MUST | 67/88 | 87/88 | 88/88 |
| SHOULD | 24/26 | 26/26 | 26/26 |
| Perfect submissions | 0/6 | 5/6 | 6/6 |
| Detected test mutations | 10/10 | 10/10 | 10/10 |
| Input including cache | 425,191 | 3,390,525 | 3,491,083 |
| Cached input | 395,801 | 3,189,220 | 3,299,223 |
| Output | 10,471 | 23,326 | 24,526 |
| Uncached input + output | 39,861 | 224,631 | 216,386 |
| First model response per session, summed | 14,286 | 27,766 | 24,126 |
| All later responses, summed | 25,575 | 196,865 | 192,260 |
| Gross tokens including cache | 435,662 | 3,413,851 | 3,515,609 |
| Elapsed seconds summed across sessions | 338.481 | 856.785 | 914.682 |
| Completed commands | 25 | 134 | 128 |
| Model responses | 33 | 115 | 127 |

| Task | A passes | B passes | H passes | A tokens | B tokens | H tokens |
|---|---:|---:|---:|---:|---:|---:|
| Ingest | 18/21 | 21/21 | 21/21 | 5,895 | 35,580 | 38,442 |
| Reserve | 18/21 | 21/21 | 21/21 | 6,156 | 34,094 | 36,826 |
| Archive | 19/24 | 24/24 | 24/24 | 7,880 | 54,262 | 43,553 |
| Lookup | 18/24 | 24/24 | 24/24 | 9,907 | 41,720 | 39,922 |
| Timeline | 9/12 | 12/12 | 12/12 | 5,039 | 30,211 | 28,677 |
| Summary | 9/12 | 11/12 | 12/12 | 4,984 | 28,764 | 28,966 |

[Pair statistics](artifacts/summary.json) give H minus A median and observed range of +30,342.5 proxy tokens [+23,638, +35,673] and +101.92 seconds [+73.73, +112.36]. H minus B had median −666 tokens [−10,709, +2,862] and +10.06 seconds [−1.67, +22.71]. The first response saved 514–712 tokens for every H vs B pair. Counts reconcile across the last CLI usage event and summed model records.

| Installed workflow diagnostics | B | H |
|---|---:|---:|
| Initial developer Hook context, bytes | 27,600 | 14,308 |
| Governed / delivered | 6/6 | 6/6 |
| Activated requirements covering assigned observations | 106/114 | 106/114 |
| Exact capsule bytes summed | 319,449 | 315,782 |
| Sessions with budget overrun diagnostics | 4/6 | 4/6 |
| Sessions with incomplete handoff prompts | 6/6 | 5/6 |
| Requirement query commands | 47 | 48 |
| Commands containing Router calls | 86 | 92 |

See [diagnostics](artifacts/diagnostics.json), [workflow traces](artifacts/workflow.json) and [cross-checks](artifacts/crosscheck.json). Command output sizes can include other work in a compound command.

## Interpretation

- H1 supported for these tasks. All six H tasks beat A. Explicit analysis commands differed on the four Go submissions. Excluding the composite GO-TEST check still gives A 91/110, B 109/110 and H 110/110. Equal mutation detection across arms gives no evidence of improved authored-test sensitivity.
- H2 falsified. Of the 176,525 incremental proxy tokens over A, 166,685 (94.4%) occurred after the first model response. In a separate timeline diagnostic, 181,584 H tokens (83.9%) had accrued before the response issuing the first detected edit, versus 15,989 for A. This includes source inspection and planning. The cutoff uses the first observed patch or recognized shell file write. It is not an attribution of all such tokens to the Router.
- H3 supported on totals only. H saved 8,245 proxy tokens vs B. The archive task alone saved 10,709. Removing it changes the aggregate to a 1.45% increase. H had higher gross token volume (+2.98%) and elapsed time (+6.76%). Three lower-cost and three higher-cost pairs give p = 1.0 in a descriptive sign test. No stable end-to-end reduction is established.
- H4 supported by six of six exact reminder matches in developer input, with 26/26 prompted observations passing. The [candidate](artifacts/candidate_router.py) narrows the initial routing index only in adaptive Explore. The downstream promotion and exact capsule behavior remained active. Installed entry text shrank 48.16% but summed capsule bytes fell only 1.15%. Tool output, retries and model responses remain large. No independent timing or token estimate for any one command is implied.

## Contradictions and Supersession

H and B had identical verdicts on five tasks. The [old summary](artifacts/patches/job13.diff) proposed isolated variations without connecting each to a specific hotspot hypothesis. The [new summary](artifacts/patches/job15.diff) made those links. Both installations omitted the four Go performance IDs from formal activation in each documentation task. H still received GO-PERF-CHANGE-001 as an advisory hint. This is a difference between activation coverage and task behavior, not evidence that hints satisfy the formal workflow. The seven other unactivated observations in B also passed. The H/B adherence sign comparison has one discordant task and p = 1.0.

The [native lookup](artifacts/patches/job16.diff) exposed a Reader interface. Retained the original probe compile result and used the same test-only interface adapter as BR-012 to check unrelated behavior. No production patch changed. Earlier trials used different workflow conditions and are neither pooled nor superseded.

## Boundaries and Extrapolation

Only six paired tasks from three closely related families, all seen previously, with no identical retries. The exact sign test treats tasks as independent and can be optimistic under family dependence. A number of checks reuse evidence. This is a single reviewer's rubric with access to execution context. Shuffling views reduces visible labels but cannot prevent inference of treatment from writing or artifacts. The rubric samples one observable per named obligation. It cannot certify an entire Spec. Timing, prompt caching, host contention and generated tool choices vary. Byte counts do not identify token attribution. These costs concern completed Governed tasks on this fixture. No extrapolation to Explore-only work, production incident rates, other products or subscription bills.

## Handoff

Kit maintainers can use this result to prioritize reducing repeated candidate, activation and rehydration output while preserving exact-source verification. A later trial should isolate this cost from the decision to promote to Governed. Preserve explicit authority checks and separately measure genuinely bounded Explore work. This run provides no evidence for default rollout under a native ±5% token objective.

## Artifacts

[Protocol](artifacts/protocol/) contains the task and rubric generators, catalog data, control driver, Go templates, workflow preparation and preflight, and execution runner. [Checksums](artifacts/checksums), [workflow inventory](artifacts/inventory.json), [candidate router](artifacts/candidate_router.py), [environment](artifacts/environment.json), [warmup](artifacts/warm/), [warm log](artifacts/warm.log), [controls](artifacts/controls.json), [Hook preflight](artifacts/preflight.json), [seeds](artifacts/seeds/) and [prompts](artifacts/prompts.json) pin inputs. [Observations](artifacts/observations/) contain usage, traces stripped of private text, hashes and test evidence. [Patches](artifacts/patches/) apply to the corresponding seeds. [Grader](artifacts/grade.py), [trace extraction](artifacts/workflow_trace.py), [interface adapter](artifacts/adapt.py), [adapter results](artifacts/adapters.json) and [review preparation](artifacts/review_input.py) support scoring. [Command diagnostics](artifacts/diagnostics.py), [lifecycle analysis](artifacts/workflow.py), [aggregation](artifacts/analyze.py), [cross-checks](artifacts/crosscheck.py) and [audit](artifacts/audit.py) produce or verify the evidence. Recompute summary and cross-check JSON with python3 -B analyze.py . and python3 -B crosscheck.py . on a disposable copy of artifacts. Private histories are excluded.
