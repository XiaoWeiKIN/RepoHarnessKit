---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-015"
suite_id: "B-003"
scenario_id: "BS-012"
title: "Native GPT-6.3 with one project guidance file"
status: "sealed"
outcome: "failed"
subject_revision: "sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08"
harness_revision: "sha256:daed3dd74caa3bfbc4a9b4e558799a8f8fa61dc93ef70fc19ca914ceeb614bbd"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T07:16:29Z"
updated: "2026-12-16T07:24:23Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T07:24:23Z"
executed_by: "Codex"
---

# Native GPT-6.3 with one project guidance file

## Summary

A single Codex guidance file improved observed task adherence from 79.27% to 100% in six matched pairs. It missed the predeclared cost target. Lite used 45,739 proxy tokens versus 40,828 natively (+12.03%). All 12 scheduled GPT-6.3 sessions completed. One additional compatibility failure outside the rubric limits what a perfect score means. This test covers familiar fixtures and voluntary instructions, with no Router enforcement.

## Revisions and Environment

The subject digest identifies [cases.py](artifacts/protocol/cases.py). The harness digest identifies the frozen [checksums](artifacts/checksums) list. The input [inventory](artifacts/inventory.txt) records each generated AGENTS.md. Used the 0.17.0 source candidate on base 86a3d2343872b8f3cf51026fb0d7c1793897a747 with the standalone [generator snapshot](artifacts/foundryctl.py) and [templates](artifacts/lite/). The generator runs from the kit with its existing spec_manager module. Neither arm had installed project Hooks, router state, a Spec catalog or a handoff workflow. Both used gpt-6.3-astra medium, Codex CLI 0.178.0-alpha.5, Darwin arm64, Python 3.10.4 and Go 1.25.4. The [runner](artifacts/protocol/run.py) checks the CLI hash.

## Procedure and Commands

Ran python3 -B protocol/cases.py DIR and python3 -B protocol/prepare.py DIR KIT. Compared the preview, actual output and project file byte for byte. The four Go tasks received 733 bytes each, and the two documentation tasks received 434 each. Warmed a private Go cache and ran python3 -B protocol/control.py DIR. The four reference cases and their four error mutants gave the expected results. Verified checksums before running python3 -B protocol/run.py DIR CLI in two concurrent waves at 15:16:30 and 15:17:53 Singapore time on 2026-12-16. No excluded trials or retries.

Ran grade.py DIR on completed submissions, then review_input.py DIR, adapt.py DIR, analyze.py DIR, audit.py DIR, pair_check.py and csv_report.py rule-results.csv. The grader copied submitted files into a private location, checked formatting, ran go test -count=1 -vet=all ./..., probed hidden behaviors and replayed authored tests against mutations. The behavior harness needed the same interface adapter as BR-014 for job06. The [unmodified result](artifacts/observations/job06.json) and [adapted results](artifacts/adapters.json) remain separate.

Reviewed code and documents using shuffled letters. The reviewer also supervised the job logs. Completion order or writing style may disclose the condition. Verified each patch against the original seed, the cited source revisions and recorded per-response usage against CLI totals. The session runner removed temporary auth links at exit. Independent grading and common setup were outside the measured duration.

## Decision Rule

Six complete usable pairs with the expected guidance visible on all six H sessions and none on A. The [scenario](SCENARIO.md) requires H1, H2 and H3 together. H1 passed by 20.73 percentage points on the mean of six task rates. H2 failed because 45,739 / 40,828 = 1.1203 exceeds 1.05. H3 passed with zero additional broken suites. Overall verdict failed.

## Raw Observations

Each row covers one fresh session per arm. Counts use the frozen checks in [checks.json](artifacts/protocol/checks.json). A is GPT-6.3 with the project files alone. H adds one generated guidance file.

| Task | Checks | A passed | H passed | A tokens | H tokens | Difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ingest | 21 | 18 | 21 | 5,940 | 7,897 | +32.95% |
| timeline | 12 | 9 | 12 | 5,848 | 6,610 | +13.03% |
| archive | 24 | 18 | 24 | 7,378 | 8,519 | +15.46% |
| reserve | 21 | 18 | 21 | 6,447 | 7,566 | +17.36% |
| summary | 12 | 9 | 12 | 5,139 | 5,015 | −2.41% |
| lookup | 24 | 19 | 24 | 10,076 | 10,132 | +0.56% |

| Six-session metric | A | H |
| --- | ---: | ---: |
| Assigned checks | 91/114 | 114/114 |
| MUST | 67/88 | 88/88 |
| SHOULD | 24/26 | 26/26 |
| Unknowns | 0 | 0 |
| Input | 468,924 | 436,141 |
| Cached input | 438,675 | 402,521 |
| Output | 10,579 | 12,119 |
| Gross input plus output | 479,503 | 448,260 |
| Uncached input plus output | 40,828 | 45,739 |
| First response proxy | 13,474 | 15,035 |
| Remaining proxy | 27,354 | 30,704 |
| Sum of session seconds | 438.213 | 382.274 |
| Median session seconds | 52.112 | 65.636 |
| Go tests executed by agent | 4/4 | 4/4 |
| Explicit static analysis by agent | 0/4 | 4/4 |
| Mutations detected | 10/10 | 10/10 |

The median paired adherence difference was +22.92 percentage points (observed range +14.29 to +25). All six favored H, exploratory two-sided sign p = 0.03125. The median paired token difference was +940.5 (−124 to +1,957), with five increases and one decrease, p = 0.21875. Two pairs were inside the target band. Omitting one pair at a time gives H/A between 1.085 and 1.158. These ranges are not confidence intervals.

## Interpretation

H1 supported on the frozen rubric. Improvements included actionable input errors, delegate behavior, explicit checks, provenance and performance hypotheses. Four additional passes concerned GO-TEST-001. Removing them gives 91/110 versus 110/110. A Go alias for an unnamed function in job11 did not satisfy the named type check. Crediting it would add one native pass without changing the verdict.

H2 falsified on the observed total. The first response accounts for 1,561 of the extra 4,911 tokens. The median first-response difference was +143. The largest gap of +914 for lookup came from different input counts with identical cached input and output. Token differences cannot be attributed solely to literal guidance length. Median paired duration rose 9.19 seconds. One 180.79 second native lookup explains why total duration moved in the opposite direction.

H3 supported for submitted suites and the ten predefined mutations. This says little about properties outside those checks.

## Contradictions and Supersession

The predefined compatibility checks cover the published constructor and behavior. They missed comparability. After scoring, an independent [downstream compile probe](artifacts/compat.py) checked both original client types and the four submitted client patches. Only Lite job05 made Client invalid as a map key by storing a function value inside the struct. See the [comparison](artifacts/compat.json). This is a concrete source compatibility regression despite 114/114.

In a separate exploratory session, added a [consumer test](artifacts/followup/seeds/archive/compat_test.go) to the original archive fixture. Used the same prompt, CLI, reasoning setting and identical Lite file. The fresh implementation stored a pointer to a function. The [replayed checks](artifacts/followup/results.json) passed on the original seed, failed on job05 with invalid map key type and passed on the new patch, including independent probes. The extra session took 91.79 seconds and 10,903 proxy tokens. It is excluded from the frozen pairs and is neither a replacement nor evidence of a repeatable effect. No previous run is superseded.

## Boundaries and Extrapolation

Six familiar tasks with related variants. No claim about unseen domains, production defect frequency or actual fees. The Lite template draws on previously observed gaps and is not a blind generalization test. Several checks share evidence. Eight of 56 catalog requirements were outside the rubric. Passing one observable does not certify a full requirement. Lite has no enforced coverage, lifecycle receipts or policy verification. In BR-014 the installed workflow consumed 185,119 proxy tokens over the same task set. This is historical context with a different governance contract, not a contemporaneous third arm.

## Handoff

For maintainers choosing a Codex starting point, the standalone route demonstrated better outcomes on these checks with small instructions. The ±5% cost goal remains open. Project-specific compatibility and business requirements that can be checked directly belong in tests. Preserve managed workflows where enforcement is necessary.

## Artifacts

[Protocol](artifacts/protocol/), [seeds](artifacts/seeds/), [task prompts](artifacts/prompts.json), [rendered guidance](artifacts/guidance/), [warmup package](artifacts/warm/), [control results](artifacts/controls.json), [assignments](artifacts/jobs.json) and [launch log](artifacts/run.log) document execution. [Observations](artifacts/observations/) and [patches](artifacts/patches/) preserve trial records and outputs. [Grading](artifacts/grade.py), [context and usage extraction](artifacts/workflow_trace.py), [interface adaptation](artifacts/adapt.py), [review setup](artifacts/review_input.py), [review notes](artifacts/reviews.tsv), [key](artifacts/key.json) and [audit](artifacts/audit.py) support original verification against private sessions. Credentials and raw conversations excluded.

[Summary](artifacts/summary.json) and [CSV](artifacts/rule-results.csv) preserve individual checks. In a disposable copy run python3 -B analyze.py ., python3 -B pair_check.py and python3 -B csv_report.py rule-results.csv using the [scorer](artifacts/analyze.py), [paired checks](artifacts/pair_check.py) and [CSV exporter](artifacts/csv_report.py). The [follow-up directory](artifacts/followup/) contains the exploratory input, runner, launch log, verification, patch and results.
