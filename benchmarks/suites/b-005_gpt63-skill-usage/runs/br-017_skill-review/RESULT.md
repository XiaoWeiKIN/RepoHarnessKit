---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-017"
suite_id: "B-005"
scenario_id: "BS-014"
title: "Eight active Skill reviews under four conditions"
status: "sealed"
outcome: "passed"
subject_revision: "sha256:d232205806603fffc30ee447e93bfa58c79220d80e0c94626e511472fd0abea5"
harness_revision: "sha256:ef8361aaa8c5abfdaa4ca7df35f14859857f49a46986e54edf4be1412423693d"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T08:20:56Z"
updated: "2026-12-16T08:27:49Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T08:27:49Z"
executed_by: "Codex"
---

# Eight active Skill reviews under four conditions

## Summary

On eight Chinese read-only review tasks, the compact Skill set (C) used 69,867 uncached-input-plus-output tokens versus 101,797 for the original working tree (B). This was 31.37% lower. The primary gate passed. All four arms got all 48 binary judgments right, including ten critical authorization items. A rationale in the native arm still suggested an incorrect follow-up. The binary task had a ceiling effect. Compact guidance used 42.73% more proxy tokens than native (A). Additional CLI preflight (D) did not reduce total cost versus C.

## Revisions and Environment

The subject digest identifies [fixture file hashes](artifacts/files.json). The harness digest identifies the [frozen checksum list](artifacts/checksums). The [content-addressed corpus](artifacts/guides.json) captures original and compact text separately from the checkout. B was the pre-edit 0.17.0 working tree on 86a3d2343872b8f3cf51026fb0d7c1793897a747, not the older personal installation. C and D use the current compact candidate. Each trial received its assigned entry text verbatim when applicable and the matching local reference directory. No personal Skill or project hook installation was necessary.

Darwin arm64, Codex CLI 0.178.0-alpha.5, SHA-256 3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56, gpt-6.3-astra medium in 32/32 records. Local o200k_base counts from tiktoken 1.0.22 are separate estimates.

## Procedure and Commands

In a temporary directory used python3 -B protocol/fixture.py with the distribution's benchmark templates to create a synthetic immutable fixture. An initial setup attempt lacked template assets. Supplied those assets and generated one fixture before freezing. Only its copies were altered. Ran protocol/prepare.py with the snapshots, normalized machine-specific path prefixes and confirmed four intact and four drifted controls with benchctl evidence-ref. Fixed the key before launch. Ran python3 -B protocol/run.py DIR CLI on the frozen inputs. Four waves launched at 16:20:57, 16:21:26, 16:21:56 and 16:22:27 Singapore time on 2026-12-16. One job per task and arm, no exclusions or replacements. Raw durations cover CLI start through exit, excluding shared setup, D preflight generation and grading.

Ran python3 -B grade.py and python3 -B analyze.py in DIR. Verified the received user text, model, usage sums, CLI and transcript hashes, and final contents of each work directory against its expected files. Examined verdicts and findings separately. Command counts use observed CLI command records. The runner unlinked temporary authorization files at exit. Replayed the evidence preparation and scoring on a scratch copy.

## Decision Rule

All 32 sessions completed. Proxy ratio C/B = 69,867 / 101,797 = 0.6863, meeting the ≤0.80 threshold. Both C and B scored 48/48 with zero critical false approvals. C produced eight valid answers with six nonempty reasons. All workspaces matched the assigned files after execution. No statistical significance requirement was set. H3 and H4 are secondary, outside the primary gate.

## Raw Observations

Each task has one matched quartet. Entry estimates use the standalone SKILL.md bytes. A through D show end-to-end proxy tokens including model responses and tool interactions. Judgment-level data is in [decisions.csv](artifacts/decisions.csv).

| Skill | B entry | C entry | A native | B full | C compact | D preflight |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| repo-foundry-ai | 1,978 | 446 | 5,427 | 7,799 | 7,696 | 12,423 |
| architecture-design | 1,771 | 408 | 6,147 | 8,605 | 7,457 | 6,297 |
| design-documentation | 1,868 | 408 | 5,790 | 12,032 | 8,703 | 8,481 |
| engineering-case-study | 2,462 | 456 | 5,842 | 15,003 | 7,885 | 7,992 |
| engineering-research | 3,904 | 591 | 6,391 | 16,143 | 6,660 | 12,717 |
| governed-design | 2,192 | 503 | 6,958 | 13,926 | 15,166 | 6,937 |
| engineering-execution-plan | 2,098 | 595 | 6,635 | 14,166 | 7,644 | 8,629 |
| engineering-benchmark | 3,542 | 602 | 5,760 | 14,123 | 8,656 | 7,956 |

| Eight-session sum | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Workflow decisions | 40/40 | 40/40 | 40/40 | 40/40 |
| Manifest decisions | 8/8 | 8/8 | 8/8 | 8/8 |
| Critical false approvals | 0 | 0 | 0 | 0 |
| Input | 561,764 | 726,414 | 605,552 | 500,118 |
| Cached input | 516,487 | 628,307 | 539,586 | 431,969 |
| Output | 3,673 | 3,690 | 3,901 | 3,283 |
| Gross input plus output | 565,437 | 730,104 | 609,453 | 503,401 |
| Proxy tokens | 48,950 | 101,797 | 69,867 | 71,432 |
| First response proxy | 16,501 | 36,765 | 20,966 | 21,516 |
| Session seconds | 218.036 | 215.358 | 214.781 | 185.279 |
| In-session evidence-ref commands | 8 | 8 | 8 | 6 |
| All shell command records | 34 | 31 | 32 | 25 |

C minus B median −4,398 tokens, observed range −9,483 to +1,240. Seven decreases, one increase. Exploratory two-sided sign p = 0.0703125. C/B leave-one-out ratios range from 0.623 to 0.738. Median paired elapsed time difference −1.113 seconds, range −2.722 to +3.611. D minus C median −57.5 tokens, range −8,229 to +6,057. Four pairs went each way. Ranges do not represent confidence intervals.

## Interpretation

H1 supported for the tested workload. The eight standalone entry estimates total 19,815 versus 4,009 tokens (−79.77%). Metadata alone totals 437 versus 296. The writing guide read by six professional workflows fell from 4,368 to 214 tokens, with the complete reference still local. First responses account for 15,799 of the 31,930 proxy-token gap. These are separate comparisons. They do not establish the contribution of any individual edit.

H2 supported on the frozen judgments. H3 supported narrowly. D tied C on attachment verification and reduced in-session evidence-ref invocations from eight to six. However, D also required eight preflight checks and its sessions used 2.24% more proxy tokens in aggregate. This provides no basis for requiring a preflight on every request.

H4 falsified. C and A were tied on the 40 workflow decisions. [The native research review](artifacts/answers/job18.json) correctly rejected editing a concluded synthesis but recommended a new round for subsequent evidence. The [compact review](artifacts/answers/job17.json) and [original review](artifacts/answers/job20.json) required a linked new Research record. This was a qualitative distinction outside the frozen scoring rule.

## Contradictions and Supersession

[The compact Design review trace](artifacts/observations/job24.json) showed 1,240 more proxy tokens than B. Its second command read the checker source in full with other files and returned 62,229 bytes. This coincided with a larger subsequent input. Command bytes cannot isolate the model cost or show that the entrypoint caused the read. The largest reduction was in Research. All six prose cases had command output containing the writing guide heading in each instructed arm. A heading does not prove full reading or behavioral compliance. No historical runs are superseded.

## Boundaries and Extrapolation

Single observations per arm per topic, synthetic judgments and forced Skill activation. No reliable estimate of sampling variance or generalization to authoring, CLI lifecycle transitions, deployment, implicit discovery, overlapping personal installations or production quality. The benchmark tests the combination of revised instructions and available references. The objective key checks six binary decisions, not every remedy or factual claim in the explanations. The unassisted baseline is strong on these prompts. Precomputed results use a real fixture checker, with timing excluded from the session comparison. Token usage is a proxy and not billing.

## Handoff

For Skill maintainers, the observed compact entries reduce the cost of explicitly requested reviews while retaining the tested decisions. Preserve the authority boundaries and independent integrity verification. Use separate creation and transition tasks before extrapolating to high-impact changes. The findings do not justify automatic activation on routine work.

## Artifacts

[Tasks and prompts](artifacts/protocol/tasks.py), [fixture generator](artifacts/protocol/fixture.py), [pinned fixture](artifacts/protocol/fixture.json), [fixture assets](artifacts/assets/), [checker](artifacts/protocol/benchctl.py), [preparation](artifacts/protocol/prepare.py), [runner](artifacts/protocol/run.py), [control outputs](artifacts/controls.json) and [answer key](artifacts/key.json) preserve the experiment. The intentionally synthetic BR-001 is internal to the fixture only. [Job order](artifacts/jobs.json), [launch log](artifacts/run.log), [observations](artifacts/observations/), [answers](artifacts/answers/) and the [private trace reader](artifacts/grade.py) preserve execution evidence without credentials or raw conversations.

In a disposable copy of artifacts run python3 -B restore.py to recreate the fixtures and verify controls. Run python3 -B analyze.py to regenerate the [summary](artifacts/summary.json) from observations and answers. See [restore.py](artifacts/restore.py), [analyze.py](artifacts/analyze.py), [size measurement](artifacts/sizes.cjs) and [size results](artifacts/sizes.json). Run python3 -B display.py OUTPUT_DIR in the copy with an existing output directory to recreate the [interactive view](artifacts/template.html) via the [renderer](artifacts/display.py). [Display tests](artifacts/check_report.py) require Chrome and Playwright.
