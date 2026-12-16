---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-007"
suite_id: "B-002"
scenario_id: "BS-004"
title: "GPT-6.3 lightweight workflow with live test feedback"
status: "sealed"
outcome: "inconclusive"
subject_revision: "sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T03:07:44Z"
updated: "2026-12-16T03:29:57Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T03:29:57Z"
executed_by: "Codex"
---

# GPT-6.3 lightweight workflow with live test feedback

## Summary

Lite repaired all 24 target occurrences in six sessions, as did native Codex. Against full RepoHarnessKit, Lite left zero defects versus one in the four completed pairs. It used 53.0% fewer uncached input plus output tokens and 48.1% less time in those pairs. Two full sessions timed out. The predeclared joint verdict is inconclusive. Six Lite sessions used 16.8% fewer tokens than their six native counterparts. The prototype adds live database feedback and changes the amount of guidance, so individual effects remain unknown.

## Revisions and Environment

[Environment](artifacts/environment.json) records the archive, RepoHarnessKit 0.15.5 candidate at 86a3d23, CLI 0.178.0-alpha.5, Go 1.25.4, PostgreSQL 16.12 and Goose 3.26.0. All 18 sessions reported gpt-6.3-astra. Requested reasoning was medium. A is native Codex with business documents. B adds the adaptive project workflow. C is A plus bounded retrieval and a PostgreSQL feedback channel described in [the prototype guide](artifacts/LITE.md). No shipped runtime or default was changed.

## Procedure and Commands

The [frozen scenario](SCENARIO.md) controls execution. The reference passed all 18 checks, isolated faults each failed exactly one and combined subjects each failed four. Unscored retrieval calibration corrected an ACK substring collision with rollback. All three selected public suites detected failures before repair and passed on reference. The [runner](artifacts/protocol/run.py) launched three waves starting at 03:07:48, 03:15:51 and 03:20:07 UTC on December 16, 2026. Two triples ran concurrently per wave, with six distinct arm orders overall. There were no replacement sessions. Agent sandboxes restricted loopback tests. The coordinator ran go test -count=1 ./... on all 18 work copies and all passed.

Using a working copy of artifacts, the host ran python3 -B grade.py DIR to evaluate pristine tests and hidden PostgreSQL behavior, then integration.py DIR for eight original contracts on fresh databases. Supplemental integration.py DIR --submitted included modified integration tests in ten copies. The submitted rechecks did not replace any scores. The coordinator checked the 18 log hashes and source deltas, verified guide delivery and removed the temporary PostgreSQL container, authentication links and build caches.

## Decision Rule

B and C completed four pairs. H1 matched the predicted direction in one pair, with three ties. The sign test on the sole discordant pair gives p = 1.0. H2 matched in four of four pairs, p = 0.125. The rule required six complete pairs and p below 0.05 on both endpoints. H3 held in all six C sessions. The joint outcome is inconclusive. A and C tied on all six quality comparisons. No relative reduction exists against A's zero residual count. Repeated tasks make all significance values descriptive.

## Raw Observations

[Session data](artifacts/observations/) and [paired calculations](artifacts/summary.json) record individual outcomes. Columns list A / B / C. Tokens are input less cached input plus output. A dash indicates missing usage or excluded primary score.

| Task | Round | Misses | Tokens | Seconds |
|---|---:|---|---|---|
| Resolution | 1 | 0 / 0 / 0 | 22,710 / 45,996 / 19,920 | 111.6 / 189.5 / 109.6 |
| Resolution | 2 | 0 / 0 / 0 | 22,326 / 32,602 / 20,489 | 100.3 / 199.6 / 108.5 |
| Rollout | 1 | 0 / — / 0 | 31,873 / — / 21,699 | 153.6 / timeout / 113.2 |
| Rollout | 2 | 0 / 0 / 0 | 30,061 / 62,053 / 25,932 | 171.1 / 278.5 / 122.5 |
| Receipt | 1 | 0 / 1 / 0 | 31,910 / 52,260 / 24,243 | 154.9 / 252.1 / 136.6 |
| Receipt | 2 | 0 / — / 0 | 28,112 / — / 26,665 | 146.7 / timeout / 131.1 |

Clean delivery was 6/6, 3/6 and 6/6. Among completed sessions, missed targets were 0/24, 1/16 and 0/24. Newly failing guards were 0/84, 0/56 and 0/84. Among matched B/C pairs, misses were 1/16 and 0/16. The 24 targets count two repetitions of 12 distinct defects.

| Completed pairs | Token totals | Median token delta [range] | Seconds summed | Median seconds delta [range] |
|---|---|---|---|---|
| B → C, four | 192,911 → 90,584 | −27,046.5 [−36,121, −12,113] | 919.667 → 477.237 | −103.26 [−156.00, −79.92] |
| A → C, six | 166,992 → 138,948 | −3,459.5 [−10,174, −1,447] | 838.203 → 721.582 | −16.90 [−48.62, +8.20] |

| Arm, completed | Input | Cached subset | Output | Input plus output including cache |
|---|---:|---:|---:|---:|
| A, six | 2,055,737 | 1,909,854 | 21,109 | 2,076,846 |
| B, four | 4,170,972 | 4,000,912 | 22,851 | 4,193,823 |
| C, six | 1,899,784 | 1,778,141 | 17,305 | 1,917,089 |

Including cached tokens changes the paired reduction to 70.7% against B and 7.7% against A. No token measure here estimates subscription costs. Elapsed seconds sum individual sessions even when concurrent.

## Interpretation

The [input and output audit](artifacts/lite-evidence.json) found the whole generated guide in all six C inputs and the database results in tool outputs. Each guide was 3,073–4,054 bytes. Pre-edit selection and verification took 28.218 seconds in total. Eight subsequent public checks took 29.105 seconds inside the timed sessions. All six final production digests matched successful verification. Initial failures occurred in each C trial. The checks exercised existing public tests and could not reveal the coordinator's hidden assertions.

[Receipt B1](artifacts/observations/receipt-1-B.json) retained APPLIED when a later report contradicted the applied hash. The expected transition is PENDING. Both its hidden Drift check and the original HTTP PostgreSQL integration test failed. Lite's [first receipt attempt](artifacts/observations/receipt-1-C.json) received the pre-edit failure at reconcile_integration_test.go line 149 and passed after editing. A [post-hoc replay](artifacts/replay.json) ran the exact three selected receipt tests on comparable saved implementations. It detected both B1 misses from BR-006 and BR-007, while both A1 implementations and C1 passed. These rechecks support the detection mechanism, without establishing what caused the agent's repair. Native Codex also passed without that feedback.

## Contradictions and Supersession

Full rollout 1 and receipt 2 reached 480 seconds without a completed turn. The logs do not establish the reason for the pauses. Both saved work copies passed all 18 hidden checks and eight original integration checks. They count against clean delivery, with no additional observed business failures. Their missing token totals were excluded. Affected pairing can bias elapsed and token comparisons. BR-006 remains a separate earlier run, not an additional control sample.

## Boundaries and Extrapolation

Three known tasks on a single APM project constrain interpretation. The C vocabulary and selection rules were tuned for this project after reviewing BR-006. C has privileged access to public database test results that A and B did not receive during their sessions. No hidden suite was provided to any arm. No attribution between retrieval, reduced instructions and validation is possible here. Results do not cover a held-out project, MySQL, PostgreSQL 17, new-feature prevention, concurrent production workload or long-running deployment.

## Handoff

Maintainers can use this pilot to plan an unseen-task comparison with the same database feedback available to each arm, then vary retrieval and instruction size separately. Keep the production governance decision open.

## Artifacts

[Protocol](artifacts/protocol/), [checksums](artifacts/checksums), [environment](artifacts/environment.json) and [control matrix](artifacts/controls.json) identify the inputs. [grade.py](artifacts/grade.py) produced [observations](artifacts/observations/). [integration.py](artifacts/integration.py) produced [original](artifacts/integration/) and [submitted](artifacts/submitted-integration/) results. [diagnostics.py](artifacts/diagnostics.py) produced [trace indicators](artifacts/diagnostics.json). [audit_lite.py](artifacts/audit_lite.py) checked [live feedback](artifacts/lite-evidence.json). [replay.py](artifacts/replay.py) produced the [detector replay](artifacts/replay.json). [review.py](artifacts/review.py) generated [private diff hashes](artifacts/review.json). [summary.py](artifacts/summary.py) recomputes [aggregates](artifacts/summary.json) on a copy. Unfiltered session logs and temporary work trees stay outside the bundle.
