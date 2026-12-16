---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-010"
suite_id: "B-002"
scenario_id: "BS-007"
title: "GPT-6.3 business decisions under a native token budget"
status: "sealed"
outcome: "failed"
subject_revision: "sha256:f16c8ea74be862575fc11f0758d80eb5b3c6d3cab087741c7ec0f6553726fa24"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T05:43:41Z"
updated: "2026-12-16T05:58:58Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T05:58:58Z"
executed_by: "Codex"
---

# GPT-6.3 business decisions under a native token budget

## Summary

GPT-6.3 Astra missed 21 of 36 synthetic business decisions when given code alone, 15 with a searchable decision archive, and zero when a lightweight Harness supplied the applicable entry. All 36 sessions finished. The six APM operations each improved under proactive delivery relative to code alone.

**The joint gate failed.** The guided arm used 58,075 proxy tokens versus 71,181 for native, 18.41% fewer. This falls below the prespecified 95% floor. The experiment supports a quality gain on this fixture with lower observed token consumption. It does not establish the requested equal-budget result.

## Revisions and Environment

The [environment record](artifacts/environment.json) pins the Task 3 archive of XiaoWeiKIN/repoharness-agent-benchmark at 73f08883, RepoHarnessKit at 86a3d234 and the desktop CLI binary. Subject revision is the SHA-256 of the two shasum -a 256 lines for f.tar.gz and protocol/cases.py in that order. [Protocol digests](artifacts/checksums) match the frozen scenario. The [tree audit](artifacts/audit.json) records the seed digest and common internal tree for every task. No change to the production workflow.

MacOS 15.7.3 arm64, Go 1.25.4, Python 3.10.4, Codex CLI 0.178.0-alpha.5, gpt-6.3-astra medium. The CLI availability check used only an OK request and is excluded from measurements.

## Procedure and Commands

Applied the [scenario](SCENARIO.md) using a private directory DIR. Extracted the named source paths from the pinned archive, warmed the offline build cache and ran python3 -B protocol/cases.py DIR and python3 -B protocol/control.py DIR. Verified all 12 correct variants, 36 isolated inversions and 12 full inversions before scoring. Confirmed all 12 guide selections. One exploratory control build failed Go vet on a redundant boolean expression before the protocol was frozen. Simplified the generated expression and reran every control.

Ran python3 -B protocol/run.py DIR CLI in six waves on 2026-12-16 Singapore time. The [launch log](artifacts/run.log) records all 36 starts and finishes. Each operation used the same user request across both version assignments and all three arms. No model retries or replacement sessions. The investigation scripts ran outside the workspaces and overlapped later waves, so shared resource contention can affect elapsed time.

Ran python3 -B grade.py DIR on completed sessions. Replayed go test -count=1 ./... outside the CLI sandbox and go test -count=1 -json ./internal/report on clean copies with submitted implementation files and pristine tests. No database. Ran test_replay.py and matrix.py with DIR as exploratory checks. Used summary.py DIR, audit.py DIR LOCAL_OUTPUT and check_data.py DIR for aggregation and validation. Removed credential links at session exit and disposable build caches after use.

## Decision Rule

On the primary comparison, H had fewer misses than A in all six task families. The two-sided exact sign probability is 2 × (1/2)^6 = 0.03125. H had no guard failures and all 12 submitted suites passed in coordinator grading. H/A token ratio = 58,075 / 71,181 = 0.8159. BS-007 requires 0.95 through 1.05 inclusive. The cost interval alone determined the failed outcome. The band was applied to observed totals. No output was padded, truncated or rerun to force a match.

## Raw Observations

Each arm completed 12 sessions. A had no external record, B had the full archive, and H had the same archive plus a single retrieved entry. One miss means at least one of two inputs for that rule failed. A guard failure counts once per submission. Both versions correct means the same decision position passed for both opposing policies.

| Arm | Rule misses | Submissions affected | Guard failures | Strict pass | Both versions correct | Complete text visible |
|---|---:|---:|---:|---:|---:|---:|
| A | 21/36 | 12/12 | 2/12 | 0/12 | 1/18 | 0/12 |
| B | 15/36 | 10/12 | 1/12 | 2/12 | 5/18 | 2/12 |
| H | 0/36 | 0/12 | 0/12 | 12/12 | 18/18 | 12/12 |

| Task | A misses | B misses | H misses | A tokens | B tokens | H tokens |
|---|---:|---:|---:|---:|---:|---:|
| Fleet | 4 | 1 | 0 | 12,440 | 10,755 | 9,876 |
| Alert | 3 | 3 | 0 | 12,109 | 12,367 | 10,761 |
| Batch | 3 | 1 | 0 | 11,393 | 12,143 | 8,810 |
| Binding | 3 | 3 | 0 | 10,217 | 21,862 | 9,565 |
| Release | 3 | 3 | 0 | 14,324 | 15,193 | 10,919 |
| Audit | 5 | 4 | 0 | 10,698 | 10,981 | 8,144 |

| Arm | Uncached input | Cached input | Output | Uncached + output | Gross incl. cache | Commands | Summed session seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 56,346 | 1,187,895 | 14,835 | 71,181 | 1,259,076 | 73 | 799.070 |
| B | 68,536 | 1,364,279 | 14,765 | 83,301 | 1,447,580 | 80 | 855.026 |
| H | 48,191 | 808,745 | 9,884 | 58,075 | 866,820 | 53 | 608.300 |

H minus A paired median differences and observed ranges across 12 pairs were −2 [−3, −1] misses, −1,237 [−2,425, +235] proxy tokens and −17.855 [−32.202, +5.327] seconds. Total time fell 23.87%, gross tokens fell 31.15%. Nine token pairs were below the band, two inside, one above. The two inside were batch version 0 and alert version 0. A missed 3/6 rules across them and H missed 0/6. This small subgroup is selected on observed cost and cannot replace the full comparison. Leaving out any one family yields 17.1% to 20.4% savings. See [all pairs](artifacts/summary.json) and [checks](artifacts/checks.json).

All submitted suites passed in the coordinator environment. All 36 CLI traces recorded a local listener restriction during server tests. The [audit](artifacts/audit.json) separates those signals. No session was excluded.

## Interpretation

- H1 supported on this workload. The miss rate fell from 58.3% to 0%, a 58.3 percentage point reduction. All six paired task differences favored H.
- H2 falsified. Total proxy usage fell below the lower bound. H used 8,155 fewer uncached input and 4,951 fewer output tokens than A. The 53 vs 73 commands are consistent with less exploration. The traces do not establish how much of the reduction came from search, generation or cache variation.
- H3 supported descriptively. H missed 15 fewer decisions than B and used 30.28% fewer proxy tokens. B had the complete current clause in tool output in two sessions, both correct. Its other ten sessions missed 15 decisions. [Guide selection](artifacts/protocol/select_rule.py) supplied the exact active entry in all H sessions. Visibility is measured by exact text, so partial reading may be missed. The two B sessions self-selected into reading.
- H4 supported descriptively. H implemented all 18 switches correctly, A implemented one. The two [native](artifacts/patches/job01.diff) [fleet submissions](artifacts/patches/job21.diff) both chose a 300-second threshold. The [first guided submission](artifacts/patches/job03.diff) used 90 seconds and the [second](artifacts/patches/job19.diff) used 180 seconds with the corresponding changes in treatment of unknown health and test environments. The same operation and public anchors supported both decisions.

## Contradictions and Supersession

Passing authored tests did not establish business compliance. In an exploratory [reverse replay](artifacts/replays/), 0/12 A, 2/12 B and 12/12 H submitted test suites passed on the correct reference. Crediting a detected inversion only when the unchanged reference passed, the suites caught 0, 6 and 35 of 36 isolated flips respectively. [Job 26](artifacts/patches/job26.diff) tested SUPERSEDED only at the default zero generation. Its test missed the wrong implementation that charges when generation is positive. This is a test coverage gap even though its implementation passed.

A separate [input grid](artifacts/grid/) varied status, threshold, environment and overlapping release conditions. A, B and H returned 85, 66 and 0 mismatches across 394 combinations per arm. Inputs reuse the same implementations and many of the same predicates. Neither exploratory diagnostic changes the decision. B's large binding session (15,695 tokens) remains in the analysis. No earlier run is superseded.

## Boundaries and Extrapolation

The six operations are short synthetic additions over historical APM data types. The two policy versions were deliberately chosen to disagree on identical inputs. An implementation that guesses one consistent default cannot satisfy both versions. The code-only arm had no reliable route to the active decision and was explicitly allowed to make assumptions. Its miss rate cannot estimate the native model's general coding quality. The document arm could inspect the archive but had no explicit instruction pointing to the file.

The selector requires an exact operation name, a structured archive and one current entry. This run gives no evidence on generating or maintaining that archive, ambiguous retrieval, long specifications, live production workflows, or the full RepoHarnessKit distribution. Each version had one session per arm. The six related operations share one codebase. Cache variability, scheduling and sandbox failures affect the observed token and time deltas. No claim of stable cost equivalence, billing savings or equal per-session budgets.

## Handoff

RepoHarnessKit maintainers can use the measured contrast between passive availability and proactive delivery to prioritize follow-up work on external business decisions. A test on independently authored records without exact operation names would address a different retrieval question. Preserve the budget verdict for this run when comparing alternatives.

## Artifacts

- [Environment](artifacts/environment.json), [scenario](SCENARIO.md), [checksums](artifacts/checksums), [warmup](artifacts/warm.log), [controls](artifacts/controls.json), [job allocation](artifacts/jobs.json) and [run log](artifacts/run.log) document preparation and execution.
- [Protocol](artifacts/protocol/) contains [task and test generation](artifacts/protocol/cases.py), [control checks](artifacts/protocol/control.py), [selection](artifacts/protocol/select_rule.py) and [runner](artifacts/protocol/run.py). The [first archive](artifacts/ops0.json) and [second archive](artifacts/ops1.json) include active, retired and draft records.
- [Grading](artifacts/grade.py) wrote [session observations](artifacts/observations/) with raw usage, guide and output checks, test logs, tree and patch hashes. [Aggregation](artifacts/summary.py) wrote [summary](artifacts/summary.json). [Audit](artifacts/audit.py) verified identical baseline code, patch replay, model and session metadata, producing the [audit record](artifacts/audit.json).
- [Test replay](artifacts/test_replay.py) and [combination checks](artifacts/matrix.py) produced [replay outcomes](artifacts/replays/) and [grid outcomes](artifacts/grid/). [Cross-checks](artifacts/check_data.py) wrote [checks](artifacts/checks.json). [Candidate patches](artifacts/patches/) are plain diffs against the generated task directories. Raw private traces and credentials are excluded.
