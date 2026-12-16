---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-005"
suite_id: "B-002"
scenario_id: "BS-002"
title: "GPT-6.3 paired APM changes"
status: "sealed"
outcome: "inconclusive"
subject_revision: "sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T02:23:46Z"
updated: "2026-12-16T02:33:01Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T02:33:01Z"
executed_by: "Codex"
---

# GPT-6.3 paired APM changes

## Summary

Native Codex delivered 6 of 6 tasks. Adaptive RepoHarnessKit delivered 5 of 6. One Build session reached the model capacity limit after reproducing the bug and timed out at 300 seconds. The primary comparison is inconclusive. Neither workflow won a pair on code quality among the five pairs with two completed turns. Those five pairs took 199.54 s in A and 408.76 s in B, a 2.05× ratio. Uncached input plus output totaled 33,275 and 111,726 tokens, a 3.36× ratio. These totals do not estimate a bill.

## Revisions and Environment

[Environment](artifacts/environment.json) records the pinned APM archive, reviewed hook digests and toolchain. RepoHarnessKit 86a3d23 is the 0.15.5 source candidate. All 12 sessions reported gpt-6.3-astra in usage records. Each used medium reasoning. The two initial Git trees were ab377852ae3c47bed10a835df79dbda5fda4ddc9 for A and 9e2a44b5285d95d24b8ce1c7142db90a6f4c8a84 for B. The arms shared domain documentation. A excluded active project guidance as defined in the frozen runner. B used native hooks. Neither arm loaded personal workflow settings.

## Procedure and Commands

The three waves started at 02:23:48, 02:25:35 and 02:26:26 UTC on December 16, 2026. Run preparation followed SCENARIO.md with Go caches warmed on the two packages. Fresh sessions ran concurrently in groups of four. Both test-only repetitions ran in the middle wave. We did not restart failed sessions. The five-minute limit covered CLI startup through process exit. No attempt included a user intervention.

From the artifacts directory, the execution entrypoint was `python3 -B protocol/run.py DIR CLI` with a private DIR and the pinned desktop CLI. Only replay after inspecting the hook sources and matching all digests in environment.json. The runner enables trusted automation for the invocation. Use disposable projects only. The coordinator ran `python3 -B grade.py DIR` on finished sessions, `python3 -B controls.py DIR` for controls, `python3 -B diagnostics.py DIR` for trace diagnostics and `python3 -B summary.py` for aggregate results. Recompute summaries from a copy to preserve the seal. Removed temporary authentication links and build caches. Checked all 12 log hashes, all changed Go file hashes and command logs for references to held-out tests. No references were found.

## Decision Rule

One discordant pair favored A and five tied. The two-sided exact sign test gives p = 1.0. B minus A is −16.7 percentage points including the interrupted session. H1 predicted a positive sample difference. The sample contradicts that direction but does not resolve a general effect. The declared outcome is inconclusive. The incident stays in the primary score. Removing its whole pair is a supplemental sensitivity analysis.

## Raw Observations

[Session records](artifacts/observations/) include independent test output. Time is in seconds. Tokens count uncached input plus output. A is native, B is adaptive. The missing total has no completed usage event.

| Task and round | B mode | A / B accepted | A / B seconds | A / B tokens |
|---|---|---|---|---|
| SERVICE 1 | Build | yes / yes | 33.83 / 91.61 | 6,304 / 23,121 |
| SERVICE 2 | Build | yes / timeout | 30.43 / 300.03 | 5,742 / unavailable |
| UTF-8 1 | Governed | yes / yes | 41.32 / 106.02 | 6,867 / 31,120 |
| UTF-8 2 | Governed | yes / yes | 42.42 / 118.79 | 7,282 / 32,359 |
| Sampling 1 | Explore | yes / yes | 40.76 / 49.50 | 6,258 / 12,969 |
| Sampling 2 | Explore | yes / yes | 41.22 / 42.85 | 6,564 / 12,157 |

Across six pairs, median elapsed time was 40.99 s for A and 98.82 s for B. The median within-pair difference was +61.24 s (range +1.63 to +269.60 s). For five complete token pairs the median difference was +16,817 (range +5,593 to +25,077). In the three completed fix pairs the ratios of total seconds and tokens were 2.69× and 4.23×. For the two test-only pairs they were 1.13× and 1.96×.

The [seed controls](artifacts/controls.json) failed both hidden checks. Each of seven completed repairs passed its holdout and the submitted tests failed on the original implementation. The eighth session left a failing regression test and no implementation change. Original sampling tests caught one mutation. All four submitted test suites caught 12 of 12 mutations each, including the 11 previously undetected cases. Repeated mutations are checks within an attempt, not independent sessions.

## Interpretation

H2 held in the sample for both measures. [Diagnostics](artifacts/diagnostics.json) show the three complete B repairs ran 8–9 Requirement queries each. The median extra time from user message to the first recorded FileChange was 53.53 s across those three pairs. Both UTF-8 activations initially exceeded the 32,768-byte budget with 42,856 and 43,989 bytes. Each recovered with a 45,000-byte limit. All three finished B repairs received an incomplete-handoff prompt with no further FileChange events. The test-only sessions edited via shell commands, so FileChange timing is unavailable there.

The [Codex workflow](../../../../../assets/adapters/codex/engineering-specs/SKILL.md.template) recommends one candidate Spec per initial call. The [Router](../../../../../assets/core/engineering-specs/spec_router.py) applies a capsule budget and checks five labels during handoff. These observations identify opportunities to batch retrieval and simplify reporting. They cannot isolate the time cost or safety value of any individual component.

## Contradictions and Supersession

SERVICE 2 B logged a model-capacity reconnect and timed out after its regression test failed as expected. Its wall time includes waiting for the provider. No retry replaced it. During the supplementary seed control replay, Python failed to decode an intentionally invalid UTF-8 byte in test output. Escaping invalid bytes allowed that control to be recorded without changing assertions, inputs or agent attempts. No earlier run is superseded. BR-003 and BR-004 remain reserved per the existing pilot.

## Boundaries and Extrapolation

Two repetitions of three explicit tasks share one package and a hosted service. This design has little power to detect quality differences. The scores do not measure architectural decisions, compliance, long-running work or release risk. Neither a tie nor the outage establishes equivalence or harm. Mode was selected by the agent and varies with task, so differences across modes are descriptive.

## Handoff

RepoHarnessKit maintainers can use the traces to test a lighter discovery and handoff workflow against this baseline. Broader claims require tasks with more room for quality differences.

## Artifacts

[Protocol and runner](artifacts/protocol/) and [checksums](artifacts/checksums) freeze prompts, hidden tests, mutants and execution code. [Environment](artifacts/environment.json) records the source and runtime. [Observations](artifacts/observations/) contain per-attempt results from [grade.py](artifacts/grade.py). [controls.py](artifacts/controls.py) produced [controls.json](artifacts/controls.json). [diagnostics.py](artifacts/diagnostics.py) produced [diagnostics.json](artifacts/diagnostics.json). [summary.py](artifacts/summary.py) produced [summary.json](artifacts/summary.json). Private CLI logs and work copies remain temporary host data, outside this portable bundle. Each session records stdout and stderr digests. Full private trace replay requires the original host files.
