---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-014"
suite_id: "B-003"
scenario_id: "BS-011"
title: "Installed Router with batched review and short acknowledgments"
status: "sealed"
outcome: "passed"
subject_revision: "sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08"
harness_revision: "sha256:4f8cc1f41ce37255a8c6544303748b908a63b2b8c990d794862117b686ffb749"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T07:01:20Z"
updated: "2026-12-16T07:12:24Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T07:12:24Z"
executed_by: "Codex"
---

# Installed Router with batched review and short acknowledgments

## Summary

BR-014 passed the optimization gate and missed the separate native budget. Across six paired tasks, installed Core 1.8.0 with Codex 2.5.0 (H) used 185,119 uncached-input-plus-output tokens versus 217,469 with Core 1.7.0 and Codex 2.4.5 (B). H saved 14.88% overall and used fewer tokens in all six pairs. Both passed all 114 assigned checks. Native GPT-6.3 (A) used 40,122 tokens and passed 90 checks. H therefore cost 4.61 times native on this measure. All 18 fresh sessions completed. The six tasks share three templates, and the checks sample only part of the catalog.

## Revisions and Environment

The [installed inventory](artifacts/inventory.json) and [environment](artifacts/environment.json) pin the reviewed CLI, router and adapter inputs. The subject SHA-256 identifies the synthetic task generator. B is the 0.16.0 candidate tested in BR-013. H upgrades that candidate to 0.17.0. Only the installed [Core router](artifacts/candidate_router.py), [Codex Skill](artifacts/candidate-skill.txt) and manifest differ between B and H. The native hook script, AGENTS.md and locked Engineering Specifications catalog 1.9.0 were unchanged. A uses the original stand-alone tasks. All arms used gpt-6.3-astra medium via Codex CLI 0.178.0-alpha.5 on Darwin arm64.

## Procedure and Commands

Prepared the installed fixtures in private project copies. Previewed and applied upgrade --to 0.17.0 on the candidate copy only. Matching validation reported zero errors with preserved customizations and existing bootstrap markers. A repeated preview showed no pending changes. Checked hashes before enabling vetted project hooks.

Followed the [scenario](SCENARIO.md) using python3 -B protocol/prepare.py DIR OLD NEW, cases.py DIR, control.py DIR and preflight.py DIR. All four correct reference implementations and four error-identity controls produced the intended outcomes. Each H prompt produced the same short reminders as B. Ran python3 -B protocol/run.py DIR CLI in three waves of two triples. Each condition ran once per task. [Job allocation](artifacts/jobs.json) and [launch log](artifacts/run.log) preserve all timings in Singapore time on 2026-12-16. No retries or sample replacements. Timing includes Hook and workflow overhead but excludes common setup and independent grading.

Ran grade.py DIR on finished work, review_input.py DIR to shuffle artifacts under anonymous letters, and adapt.py DIR for test-only interface compatibility. Graded pristine copies with gofmt, go test -count=1 -vet=all ./..., independent probes and authored test mutations. Inspected code and documents under letter labels using the same [bounded criteria](artifacts/protocol/checks.json). Recorded [notes](artifacts/reviews.tsv) separately from the [mapping](artifacts/key.json). This is single-reviewer judgment. Stylistic cues or surrounding logs may reveal conditions. Some independent checks overlapped later sessions.

Ran diagnostics.py, workflow.py, delivery.py, analyze.py, crosscheck.py, coverage.py and audit.py with DIR. Verified usage against per-response records and applied submitted diffs to original seeds. Removed temporary credential links at exit and disposable Go caches after validation.

## Decision Rule

Six complete matched triples, all with usable usage and the expected model. The H minus B differences were all negative. The two-sided paired sign test gives 2 × (1/2)^6 = 0.03125, meeting the 0.05 gate. Equal-weight mean adherence was 100% for both. Neither arm broke a Go suite. All six H sessions promoted to Governed and returned complete combined review, digest-matched exact text visible in the response record and successful preflight. The [delivery audit](artifacts/delivery.json) distinguishes these from an epoch flag. The separate H/A target requires a ratio in [0.95, 1.05]. Observed 4.6139 with zero of six pairs inside.

## Raw Observations

The [score file](artifacts/summary.json) records 56 catalog requirements across nine Specs, including eight untested rows. Each of 48 tested requirements has one observable, repeated where applicable. No unknowns or exclusions. Each row below is one matched triple. The pass column shows counts in A, B, H order over the stated denominator per arm.

| Task | Checks | Pass A / B / H | A tokens | B tokens | H tokens | H minus B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ingest | 21 | 18 / 21 / 21 | 6,098 | 35,312 | 29,754 | −5,558 |
| timeline | 12 | 9 / 12 / 12 | 5,956 | 28,294 | 19,561 | −8,733 |
| archive | 24 | 18 / 24 / 24 | 6,866 | 41,479 | 39,568 | −1,911 |
| reserve | 21 | 18 / 21 / 21 | 6,105 | 35,090 | 28,982 | −6,108 |
| summary | 12 | 9 / 12 / 12 | 5,836 | 30,917 | 22,591 | −8,326 |
| lookup | 24 | 18 / 24 / 24 | 9,261 | 46,377 | 44,663 | −1,714 |

| Six-session metric | Native A | Previous B | Candidate H |
| --- | ---: | ---: | ---: |
| Mean task adherence | 78.57% | 100% | 100% |
| MUST | 66/88 | 88/88 | 88/88 |
| SHOULD | 24/26 | 26/26 | 26/26 |
| Input including cache | 397,487 | 3,476,542 | 2,871,976 |
| Cached input | 368,046 | 3,283,332 | 2,708,628 |
| Output | 10,681 | 24,259 | 21,771 |
| Gross input plus output | 408,168 | 3,500,801 | 2,893,747 |
| Input minus cache plus output | 40,122 | 217,469 | 185,119 |
| Summed session seconds | 410.456 | 911.112 | 812.128 |
| Router command records | 0 | 83 | 44 |
| Router stdout bytes | 0 | 832,304 | 438,021 |
| First response tokens | 14,206 | 23,907 | 23,919 |
| Later response tokens | 25,916 | 193,562 | 161,200 |
| Tokens before first edit response | 16,364 | 181,194 | 149,587 |

Paired H minus B token median −5,833, observed range −8,733 to −1,714. H minus A median +23,266.5, range +13,605 to +35,402. Leaving one task out at a time gives H/B total ratios 0.821 to 0.875 and H/A 4.377 to 4.846. These are sensitivity checks, not confidence intervals. H minus A adherence median +25 percentage points, range +14.29 to +25. H minus B adherence was tied for every pair.

All 12 Go submissions passed their own suites, were formatted and detected 10/10 mutations per arm. Native ran tests but lacked a separate analysis command in all four Go tasks. Excluding GO-TEST-001 gives 90/110 versus 110/110 and 110/110. The job08 interface did not compile with the function-shaped hidden harness. Retained the original failure and used the declared test adapter solely for behavior checks. The actual interface was still graded under the named-delegate criterion.

## Interpretation

H1 supported. H saved 32,350 proxy tokens. The [timeline](artifacts/workflow.json) puts 31,607 of the difference before the first observed edit response. The first model response itself changed by only +12 tokens in aggregate. [CLI diagnostics](artifacts/diagnostics.json) and [cross-checks](artifacts/crosscheck.json) show separate requirement-card calls falling from 45 to zero. Activation and evidence output together fell from 295,560 to 27,087 bytes. Both brief modes ran in every H session. The handoff retry count fell from six to zero.

H2 supported on the assigned checks. B and H matched on every verdict. Relative to A, the 24 additional passes include error diagnostics, invalid configuration handling, nil delegates, explicit analysis, stage comments, provenance and linking performance hypotheses to planned changes. These mix behavioral, documentation and workflow criteria. They do not represent 24 independent production bugs.

H3 falsified. The before-edit subtotal alone in H exceeded the entire A total. Rehydration still accounted for 309,948 of 438,021 Router output bytes. Four sessions per installed arm hit a capsule budget diagnostic. H used eight rehydration command records across six sessions. Early budgeting and avoiding repeated large reads warrant separate tests.

H4 supported. All six H sessions had successful combined review with its end marker and full output found in the model response records, used raw capsule delivery and passed preflight. Exact delivery covers the selected capsule. It does not establish complete selection or final adherence.

## Contradictions and Supersession

[Coverage comparison](artifacts/coverage.json) shows that explicit activation intersected 106/114 rubric instances in B and 102/114 in H, despite identical verdicts. H omitted SIM-PATH-001 on both boundary tasks and SIM-READ-001 on both client tasks relative to B. Neither arm activated the eight Go performance checks on the two documentation tasks. Both met them. Reading other sources, reminders and prior knowledge can contribute. Five of six pairs had different resolved sets. The experiment cannot attribute all savings to output compression.

All B sessions had a recorded injected epoch and preflight success. Only five had independently confirmed exact rehydration. Job13 read selected source passages after a path-ineligible performance lookup. Its complete capsule was not confirmed in the response record. We kept the session and scored its artifact independently. H was slower on archive and summary despite lower tokens. BR-013 is retained separately. No earlier sessions were pooled or superseded.

## Boundaries and Extrapolation

Six familiar tasks with one run per condition and three shared templates. The sign test treats related tasks as independent, so its nominal p-value can be optimistic. Rule counts include overlapping predicates. The task average is the primary metric. A single check per requirement does not certify whole Spec compliance. The optimization changes both CLI ergonomics and Codex instructions. Their individual effects cannot be separated. Reported tokens are a proxy, not subscription charges. CLI output bytes do not identify the exact cost of any single command. Cache and concurrent host load can change costs and timing. These results do not generalize to other repositories or unseen requirements without further evidence.

## Handoff

For Router maintainers evaluating 0.17.0, this supports the measured reduction versus 0.16.0 under the frozen workload. Preserve the case-level selection gaps, missing baseline delivery evidence and failed native budget when planning further work. Do not claim native cost parity, general Spec enforcement or release approval from this run.

## Artifacts

[Frozen protocol](artifacts/protocol/) contains task fixtures and grading criteria, preparation, mutation controls, preflight and execution. [Checksums](artifacts/checksums), [catalog](artifacts/protocol/catalog.json), [seeds](artifacts/seeds/), [requests](artifacts/prompts.json), [warm package](artifacts/warm/), [warmup](artifacts/warm.log), [controls](artifacts/controls.json) and [hook outputs](artifacts/preflight.json) document inputs. [Per-trial observations](artifacts/observations/) contain usage, private log hashes, commands by type, rule activation and test results. [Patches](artifacts/patches/) apply to the matching seeds. The [grader](artifacts/grade.py), [trace reader](artifacts/workflow_trace.py), [adapter](artifacts/adapt.py), [adapted results](artifacts/adapters.json) and [review preparation](artifacts/review_input.py) support scoring. [Delivery checks](artifacts/delivery.py), [CLI diagnostics](artifacts/diagnostics.py), [timeline](artifacts/workflow.py) and [source audit](artifacts/audit.py) run against private records. To replay the portable scoring, use python3 -B analyze.py ., crosscheck.py . and coverage.py . in a disposable copy of artifacts. [Aggregation](artifacts/analyze.py), [cross-checks](artifacts/crosscheck.py) and [coverage comparison](artifacts/coverage.py) are included. Private histories and credentials are excluded.
