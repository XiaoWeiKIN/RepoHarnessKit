---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-009"
suite_id: "B-002"
scenario_id: "BS-006"
title: "GPT-6.3 AST, runtime paths and test discrimination"
status: "sealed"
outcome: "inconclusive"
subject_revision: "sha256:546edef3d2511bd69cd4f8f604cfabd1bc2cef37e2c6443712217822bd2ea179"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T04:34:51Z"
updated: "2026-12-16T04:47:23Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T04:47:23Z"
executed_by: "Codex"
---

# GPT-6.3 AST, runtime paths and test discrimination

## Summary

On three historical MetricsQL repairs with two attempts per arm, adding Go AST instrumentation, observed call paths and regression checks to lexical retrieval left strict failures at 2/6 and increased uncached input plus output by 3.0%. All 18 GPT-6.3 Astra sessions completed. Joint improvement is **inconclusive** under BS-006.

In a separate six-case location check the first five suggestions hit a historically changed function in 3/6 cases versus 2/6. Gains came from previously studied tasks. The other three cases lost one hit. This small diagnostic does not establish transfer.

## Revisions and Environment

The [environment record](artifacts/environment.json) pins MetricsQL parents and repairs by commit and tree digest, plus the index binary and Codex CLI. The three pairs were 79f48bd5 → 59e551fe, b62ee31d → e0dbf51c and 614988e9 → fcfb7e28. The [additional pins](artifacts/localization.json) cover three retrieval-only cases.

RepoHarnessKit 86a3d234 plus the [frozen experimental scripts](artifacts/checksums) ran on macOS 15.7.3 arm64, Go 1.25.4, Python 3.10.4, Codex CLI 0.178.0-alpha.5, gpt-6.3-astra medium. Both checksum lists were verified. The enhanced workflow is a benchmark prototype. No production integration or protocol changes during scoring.

## Procedure and Commands

Prepared isolated one-commit projects from vendored snapshots and cloned warm Go caches. Built the index with `go build -o DIR/index protocol/index.go`. Ran `python3 -B protocol/score.py DIR`, then preflight.py and locate.py with the same arguments, before `python3 -B protocol/run.py DIR CLI`. DIR denotes the private trial root. The [scenario](SCENARIO.md) specifies the inputs and preparation.

On 2026-12-16 the first CLI launches in three waves were 04:34:54, 04:38:00 and 04:40:03 UTC. Each wave submitted two task triples concurrently. Submission orders rotated, actual starts varied with setup. A used native Codex, C used the lexical guide, D added runtime ranking and live test discrimination. Every arm received the same curator examples. The 480 s limit included variant setup and live checks. No exclusions, replacements, retries or timeouts.

Ran grade.py and diagnostics.py with DIR, then summary.py over the preserved records. Checked each submitted tree with `go test -count=1 ./...` and transplanted production changes alone for historical acceptance. Replayed submitted tests separately. Ran position_analysis.py, format_diagnostic.py, specificity.py and roundtrip.py with DIR for descriptive analyses. Used review.py with DIR and a local output directory for patch review. Verified source digests, model, guide visibility and receipts, then removed transient credential links and build caches.

## Decision Rule

Six complete C/D pairs met inclusion criteria. All six tied on developer-suite failure, so the exact sign test has no discordant observations. D used fewer tokens on two pairs and more on four (two-sided exact p = 0.6875). Both arms had zero new guard failures. Neither the joint improvement criterion nor the supported-worsening criterion at 0.05 was met. The two repetitions share each task. The sign test is descriptive under this dependence.

## Raw Observations

All reported costs are sums across six sessions per arm. Token proxy = input − cached input + output. Elapsed time sums individual durations, including concurrent sessions.

| Arm | Accepted | Developer failures | Residual targets | Guard failures | Red then green | Commands | Seconds | Token proxy | Cached input | Input incl. cache + output |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A native | 4/6 | 2/6 | 6/32 | 0/16 | 6/6 | 69 | 620.343 | 136,589 | 1,806,211 | 1,942,800 |
| C lexical | 4/6 | 2/6 | 6/32 | 0/16 | 6/6 | 63 | 610.022 | 129,621 | 1,672,654 | 1,802,275 |
| D enhanced | 4/6 | 2/6 | 6/32 | 0/16 | 6/6 | 68 | 655.930 | 133,550 | 1,824,178 | 1,957,728 |

| Task and repeat | A tokens | C tokens | D tokens | D − C seconds | All arms |
|---|---:|---:|---:|---:|---|
| Fold 1 | 8,129 | 7,894 | 8,314 | +9.972 | Pass |
| Fold 2 | 6,926 | 8,841 | 8,350 | −0.855 | Pass |
| Format 1 | 34,348 | 32,170 | 35,635 | +33.663 | Fail |
| Format 2 | 31,213 | 33,079 | 34,049 | +8.970 | Fail |
| Branches 1 | 27,189 | 24,458 | 23,098 | −16.530 | Pass |
| Branches 2 | 28,784 | 23,179 | 24,104 | +10.688 | Pass |

D relative to C used 3.03% more proxy tokens, 8.63% more gross tokens and 7.53% more time. Paired D minus C medians and observed ranges were +672.5 tokens [−1,360, +3,465] and +9.471 s [−16.530, +33.663]. Setup and verification totaled 13.081 s and 10.674 s for C (9 checks), 24.449 s and 29.947 s for D (8 checks). D relative to A used 2.22% fewer proxy tokens in aggregate but the median paired difference was +736 [−4,680, +2,836]. Time rose 5.74%, with median +2.414 s [−14.032, +35.263]. See [session statistics](artifacts/summary.json).

All three faulty parents passed their existing tests and failed the later developer tests. Instrumented and unmodified parents agreed on public examples. All six reproductions showed the intended discrepancy and all six controls passed. All submitted suites passed on their own implementation. All 12 guided sessions received their guide and verified the final source.

| Location metric on six cases | C | D |
|---|---:|---:|
| Top 1 hit | 2/6 | 3/6 |
| Top 5 hit | 2/6 | 3/6 |
| Correct suggestions at 5 | 2/30 | 5/30 |
| Macro recall at 5 | 19.4% | 41.7% |
| Three familiar tasks, hit at 5 | 0/3 | 2/3 |
| Three additional tasks, hit at 5 | 2/3 | 1/3 |

A hit requires at least one suggested function matching a changed pre-existing body by file, receiver and name. New functions are excluded. All first hits ranked first. The extra cases were selected after freezing ranking logic and evaluated before agent scoring.

## Interpretation

- H1 predicted fewer developer-suite misses. Falsified in sample by a tie. [Historical checks](artifacts/observations/) isolate the same formatting failure on both repetitions in all arms.
- H2 predicted a lower median paired token cost. Falsified in sample by +672.5 tokens. Format alone added 4,435 tokens across its two pairs, more than the net increase of 3,929. [Usage and timing](artifacts/summary.json) cannot identify the independent cost of any one intervention.
- H3 predicted more discriminating submitted tests. Falsified in sample by the ceiling of 6/6 in every arm. The [test check](artifacts/protocol/effect.py) observed a failure with diagnostic output on the parent and a passing suite after repair. This leaves missing contract coverage undetected.

The [rank and stack analysis](artifacts/position-analysis.json) shows Parse → simplifyConstants → simplifyConstantsInBinaryExpr → binaryOpEvalNumber for folding. D ranked that last function and expandWithExpr for OR branches first. Both tasks already passed in C. Formatting had two relevant ancestors in the paths but no direct top-five hit. D lost the lexical timestamp hit (rank 11) and missed ifnot (rank 19). Interval improved from one to three of six changed functions. Function literals lack separate probes, which limits interpretation of callback-heavy code.

## Contradictions and Supersession

[Formatting replay](artifacts/format-diagnostic.json) logged exact string mismatches while retaining parsing and idempotence assertions. Each of six format submissions had three whitespace differences and passed the remaining checks. The parent still failed reparsing. Strict outcomes stand.

[Reverse transplant](artifacts/specificity.json) found that 12 of 18 submitted test sets also rejected the developer repair, including all format and OR submissions. These disagreements cannot all be labeled false alarms. An [independent round trip](artifacts/roundtrip.json) showed the developer OR repair dropped quotes and its output failed to parse, while all six OR candidates preserved the input semantics on that example. Neither diagnostic changes the primary score.

Post-hoc interleaving of unique D and C suggestions, starting with D, hit 4/6 at depth five. No agent ran with that policy. These analyses are exploratory. BR-008 remains unchanged and is not pooled because the prompts and workflow differ.

## Boundaries and Extrapolation

Only three unique agent tasks on a previously studied Go project. The location diagnostic uses historical patches as a proxy, so alternative valid repairs can be missed. The curated pairs, single-threaded root-package instrumentation and exact historical formatting expectations limit transfer. Observed stacks cover exercised paths only. Cache behavior, concurrent scheduling and model variance affect cost. Token counts do not establish billing. The results support neither equivalence nor a general accuracy estimate.

## Handoff

RepoHarnessKit maintainers can use these results to plan the next retrieval experiment. Lexical retrieval had the lowest aggregate token cost at the same strict pass count here. A fresh project could test selective tracing and mixed ranking against that baseline, with an independent formatting contract. No default change follows from this run.

## Artifacts

- [Environment](artifacts/environment.json), [ranking hashes](artifacts/initial-ranking.sha256) and [full checksums](artifacts/checksums) pin the experiment.
- [Protocol files](artifacts/protocol/) include tasks, symptoms, extras, revision pairs, hidden queries, probe.go, score.py, preflight.py, locate.py, portable.py, index.go, trace.go, exercise.go, diagnose.py, effect.py, broker.py, verify.py and run.py for reproduction, ranking, checks and execution.
- [Controls](artifacts/controls.json), [retrieval plans](artifacts/transfer.json) and [localization](artifacts/localization.json) record preflight and ranking evidence.
- [Per-trial records](artifacts/observations/) from [grading](artifacts/grade.py) contain usage, log hashes, tests and probe outcomes. [Diagnostics](artifacts/diagnostics.json) and [summary](artifacts/summary.json) come from [trace analysis](artifacts/diagnostics.py) and [aggregation](artifacts/summary.py).
- [Position analysis](artifacts/position_analysis.py), [format replay](artifacts/format_diagnostic.py), [specificity check](artifacts/specificity.py) and [round trip](artifacts/roundtrip.py) generated the diagnostic JSON linked above. [Patch review](artifacts/review.py) records [diff hashes and sizes](artifacts/review.json). Private session histories are excluded. No external service is required to inspect the recorded measurements.
