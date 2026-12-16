---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-006"
suite_id: "B-002"
scenario_id: "BS-003"
title: "GPT-6.3 cross-module defect repair"
status: "sealed"
outcome: "inconclusive"
subject_revision: "sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T02:47:19Z"
updated: "2026-12-16T03:02:25Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T03:02:25Z"
executed_by: "Codex"
---

# GPT-6.3 cross-module defect repair

## Summary

No measurable reduction in residual business defects on these tasks. Native Codex repaired 24 of 24 target occurrences. Adaptive RepoHarnessKit repaired 23 of 24. All 12 sessions completed. One Harness session missed a state transition. The other five pairs tied. The observed net reduction was −1 and the relative reduction is undefined because native Codex left zero defects. Overall evidence is inconclusive. Aggregate elapsed time was 1.76× and uncached input plus output was 1.87× for the Harness arm.

## Revisions and Environment

The pinned APM Control Plane Task 3 fixture was upgraded to RepoHarnessKit 0.15.5 candidate 86a3d23. [Environment](artifacts/environment.json) records the hashes of the CLI, hooks, migrations and domain documents. All sessions reported gpt-6.3-astra, medium effort was requested. All six B sessions activated the native workflow in Governed mode. A retained project business documents and tests. Actor, dependency and cache setup followed the [frozen scenario](SCENARIO.md). PostgreSQL 16.12 with Goose 3.26.0 exercised the four PostgreSQL migrations. No MySQL, PostgreSQL 17, real agents in production or external services under test.

## Procedure and Commands

Before scoring, the original Up-only SQL setup lacked Goose's ledger and the reference failed setup. We discarded that temporary database and applied all four migrations with the Go-built Goose CLI. The reference then passed all 18 assertions. The [controls](artifacts/controls.json) confirm that each isolated fault broke only its own check, and each task seed broke exactly four. The original SERVICE defect and 11 constructed regressions define 12 distinct obligations. Scoring repeated them twice. A connection probe did not see tasks.

The coordinator ran the frozen [runner](artifacts/protocol/run.py) using python3 -B protocol/run.py DIR CLI after the preparation in SCENARIO.md. Review the three hook hashes and checkout before enabling this runner in a disposable environment. Waves began at 02:47:21, 02:51:44 and 02:55:22 UTC on December 16, 2026. There were no replacements or timeouts. In all sessions the sandbox prevented loopback binding by existing server tests. The coordinator reran go test -count=1 ./... on each submitted tree without this limitation. All 12 passed that suite.

From a working copy of the artifacts, python3 -B grade.py DIR checked each delivered implementation with original tests and withheld PostgreSQL contracts. The coordinator also used integration.py DIR on eight existing PostgreSQL contracts with a fresh database per run. The optional --submitted replay included changed integration test files in six sessions. This additional diagnostic and the two drift rechecks per receipt implementation do not add agent samples. The temporary database and authentication links were removed.

## Decision Rule

H1 predicted fewer residuals under B. Six pairs qualified, with zero wins for B, one for A and five ties. With one discordant pair the two-sided exact sign test gives p = 1.0. This fails to establish either direction at 0.05. Both arms had zero newly failing guards in 84 opportunities each, so H2's directional prediction also missed. Neither result establishes equivalence. H3's time and token predictions held for all six pairs.

## Raw Observations

A is native Codex. B adds the adaptive Harness. Each pair has four target checks per arm. [Summary](artifacts/summary.json) and [observations](artifacts/observations/) contain raw counts, exact durations and diagnostics.

| Task | Round | Misses A / B | Seconds A / B | Tokens A / B |
|---|---|---|---|---|
| Resolution | 1 | 0 / 0 | 91.8 / 180.2 | 18,962 / 51,985 |
| Resolution | 2 | 0 / 0 | 84.1 / 172.7 | 18,101 / 39,890 |
| Policy rollout | 1 | 0 / 0 | 144.9 / 260.6 | 28,512 / 56,381 |
| Policy rollout | 2 | 0 / 0 | 153.4 / 257.2 | 32,615 / 49,956 |
| Receipt | 1 | 0 / 1 | 145.3 / 215.3 | 32,857 / 55,471 |
| Receipt | 2 | 0 / 0 | 148.2 / 262.4 | 35,659 / 57,980 |

Clean deliveries were 6/6 and 5/6. Total session time was 767.585 and 1,348.537 seconds, summed across parallel sessions. Median paired increase was 96.2 seconds (range 70.1–115.8). Uncached input plus output totaled 166,706 and 311,663 tokens. Median paired increase was 22,468 tokens (range 17,341–33,023). These counts are not billed costs.

## Interpretation

[Receipt 1 B](artifacts/observations/receipt-1-B.json) retained APPLIED after an agent reported another hash. Its receipt planner preserved the old state on a mismatch. The original HTTP test requires PENDING at cmd/server/reconcile_integration_test.go lines 141–149. The [independent integration run](artifacts/integration/receipt-1-B.json) failed on the same behavior. The other 11 submissions passed the eight original contracts. Two [rechecks](artifacts/drift.json) reproduced that failure and all other receipt submissions passed. Count this as one missed repair. The original failure text appeared in recorded command output in the other three receipt trials, but not in this one. This observation does not establish what the model understood or why the miss occurred.

All 12 command histories included business architecture paths. All six B sessions exceeded the initial 32 KiB capsule budget and recovered, with final capsules of 42,243 to 51,089 bytes. Five received handoff prompts for missing labels. See [diagnostics](artifacts/diagnostics.json) and the [routing implementation](../../../../../assets/core/engineering-specs/spec_router.py). These are plausible places to reduce overhead. No component-specific effect has been isolated.

## Contradictions and Supersession

The missed state transition passed the same workflow's second attempt in an independent session. The offline unit suites passed even for the defective implementation. The cross-module checks discriminate behavior that unit success alone missed. This scenario has different tasks, endpoints and deadlines from BR-005 and does not supersede it.

## Boundaries and Extrapolation

The prompts named affected areas but withheld exact business rules. Results apply to the combined project guidance bundle, this single project and these bounded repairs. Two rounds of three task types cannot estimate general defect incidence. Repetitions are correlated and additional unseen regressions remain possible. The primary endpoint measures repairs, not defect prevention during new feature development.

## Handoff

Maintainers can prioritize running relevant integration tests and surfacing their exact assertions during changes. Evaluate lighter routing separately on the same inputs. This evidence does not authorize any governance change.

## Artifacts

[Protocol](artifacts/protocol/) and [checksums](artifacts/checksums) pin the runner, fault definitions, prompts, PostgreSQL setup and hidden checks. [Controls](artifacts/controls.json) and [environment](artifacts/environment.json) document the setup. [grade.py](artifacts/grade.py) generated [observations](artifacts/observations/). [integration.py](artifacts/integration.py) generated [original](artifacts/integration/) and [submitted](artifacts/submitted-integration/) PostgreSQL records. [diagnostics.py](artifacts/diagnostics.py) and [drift.py](artifacts/drift.py) produced [trace indicators](artifacts/diagnostics.json) and [drift checks](artifacts/drift.json). [review.py](artifacts/review.py) records private diff hashes and changed lines in [review.json](artifacts/review.json). [summary.py](artifacts/summary.py) regenerates [summary.json](artifacts/summary.json) on a copy. Raw logs and work trees are temporary private host data. No account credentials or private traces form part of the portable bundle.
