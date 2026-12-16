---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-016"
suite_id: "B-004"
scenario_id: "BS-013"
title: "Four GPT-6.3 arms on six dskit changes"
status: "sealed"
outcome: "failed"
subject_revision: "sha256:e3f812726b71cf163e93bcf96493c29c3da4a016f1ad5488b902d7fd2ab7d9aa"
harness_revision: "sha256:f296b30e9cf731dd1ec09acaef2ac9ebec5513890a34f9696af9ad3f125a168f"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T07:36:16Z"
updated: "2026-12-16T07:44:25Z"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
completed: "2026-12-16T07:44:25Z"
executed_by: "Codex"
---

# Four GPT-6.3 arms on six dskit changes

## Summary

On six historical grafana/dskit tasks, a fixed project note (C) passed 34 of 36 mandatory behavioral checks with 37,507 proxy tokens. Native (A) and the previously written generic Lite guidance (B) both passed 29. Adding a visible test per task to C (D) yielded the same 34 passes at 38,841 tokens. All 24 sessions completed. The primary D gate failed. Two unexpressed historical caller expectations were missed by every arm. The result concerns these upstream slices, with no generalization claim about the effect size.

## Revisions and Environment

Subject SHA-256 identifies the [seed inventory](artifacts/seed-hashes). Harness SHA-256 identifies the frozen [input checksums](artifacts/checksums). The public repository is grafana/dskit. The [source ledger](artifacts/sources.json) pins the full parent and change commits, paths and original subjects. Extracted source and tests from each parent and the reference production file at the change. Retained the license in every slice. The shared module metadata uses a9a98074f1c95631cb09fb0faa532108021498cf without the toolchain directive. The limits slice adds the original YAML v2 test dependency and checksum. This common dependency choice affected the YAML interpretation.

| Case | Change | Pinned upstream revision prefix | Main observable |
| --- | --- | --- | --- |
| shard | #567 | cbfe0ab4 | Unlimited value across zones |
| limits | #651 | 511f086c | Live map views during updates |
| csv | #888 | 0f68ca37 | CLI append and YAML replacement |
| cause | #538 | 97b2aa96 | Cancellation cause at retry limit |
| errors | #522 | a1bba127 | Ordered aggregate error traversal |
| merge | #486 | 1ff57c88 | Empty success and merged job semantics |

Darwin arm64, Go 1.25.4, Python 3.10.4, Codex CLI 0.178.0-alpha.5, SHA-256 3b5d27fa797887349bf144e55dfcd1529edb0aee72f073d0f0ec1afacc7a8b56. Every observed model was gpt-6.3-astra at configured medium reasoning. The original Lite file matches BR-015 SHA-256 6fbc1f12213c5f0b0332f73db00ba3fbe3b1a8bee1236dc599de67e404493d7f. No dskit instance was found in previous benchmark evidence or Kit assets before selection.

## Procedure and Commands

Prepared [isolated packages](artifacts/seeds/) with python3 -B protocol/cases.py DIR DSKIT KIT. Used offline builds with GOWORK=off, GOPROXY=off, GOTOOLCHAIN=local. Ran go test -mod=readonly -vet=all ./... in each seed and verified all six [baselines](artifacts/baseline.log). In DIR ran python3 -B protocol/control.py followed by python3 -B protocol/mutants.py. All six example tests rejected the seed, four because the requested API did not yet exist. All six reference implementations passed all seven probes and original tests. For each task one compilable behavioral fault was injected into the reference. Both the example and its independently authored paired assertion rejected the fault.

Verified the frozen list before python3 -B protocol/run.py DIR CLI. Two quartets launched per wave at 15:36:19, 15:37:43 and 15:39:06 Singapore time on 2026-12-16. Each arm ran once per task in a private home and project with only its initial commit. No timeouts, exclusions or replacements. Each CLI received the same task text within its quartet. Session elapsed time includes CLI startup through exit and excludes staging and grading. The runner removed auth links on exit.

Ran python3 -B grade.py as jobs completed. Rebuilt production code against pristine parents, leaving out authored tests and the D example for hidden scoring. Independently tested submitted suites with -vet=all and recorded agent commands separately. Isolated individual probes after a group compilation failure in limits. Ran size.cjs with the local tiktoken 1.0.22 o200k_base encoding, analyze.py and audit.py. Replayed every patch and checked input text, model-visible instruction files, trace hashes, scope, source bytes and per-response CLI totals. Followed up with sensitivity.py and replay_tests.py. These exploratory checks do not alter the rubric. Removed private generated build caches after verification.

## Decision Rule

Applied the [frozen scenario](SCENARIO.md). All 24 trial assignments and usage totals were verified. With 36 equally weighted assertions the 98% gate requires 36/36. D scored 34/36 (94.44%). D/A was 0.8189, outside the inclusive [0.95, 1.05] band on the low side. No candidate passed either of these two gates. The low ratios represent savings on the measured proxy. Replacing the band with a cost ceiling of 1.05 would still leave all candidates below the quality threshold.

All arms passed six designated legacy checks, six submitted suites, six scope checks and the zero-Router condition. B had 131 guidance tokens, C and D 103, below the 200-token file limit using the specified local estimate. The D test file is separate from AGENTS.md. Consumption while inspecting or running it is included. The legacy probes do not cover all public contracts.

## Raw Observations

One matched quartet per row. Cells show passed assertions out of six followed by uncached input plus output tokens. [Individual results](artifacts/rules.csv) and [session summaries](artifacts/summary.json) retain every observation.

| Task | A native | B Lite | C project | D project plus test |
| --- | ---: | ---: | ---: | ---: |
| shard | 6 / 7,660 | 5 / 5,291 | 6 / 5,136 | 6 / 5,423 |
| limits | 3 / 7,975 | 3 / 9,163 | 4 / 7,726 | 4 / 8,125 |
| csv | 4 / 10,521 | 5 / 10,092 | 6 / 6,345 | 6 / 6,343 |
| cause | 6 / 5,664 | 6 / 6,172 | 6 / 6,184 | 6 / 6,485 |
| errors | 5 / 7,666 | 5 / 4,835 | 6 / 4,808 | 6 / 4,911 |
| merge | 5 / 7,943 | 5 / 8,372 | 6 / 7,308 | 6 / 7,554 |

| Metric | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Behavioral checks | 29/36 | 29/36 | 34/36 | 34/36 |
| Targeted by D examples | 3/6 | 2/6 | 6/6 | 6/6 |
| Other checks | 26/30 | 27/30 | 28/30 | 28/30 |
| All checks passed on task | 2/6 | 1/6 | 5/6 | 5/6 |
| Explicit vet command or -vet=all | 0/6 | 6/6 | 0/6 | 0/6 |
| Input including cache | 557,183 | 527,345 | 365,190 | 410,636 |
| Cached input | 516,872 | 491,324 | 334,263 | 378,421 |
| Output | 7,118 | 7,904 | 6,580 | 6,626 |
| Gross input plus output | 564,301 | 535,249 | 371,770 | 417,262 |
| Proxy tokens | 47,429 | 43,925 | 37,507 | 38,841 |
| First responses | 14,286 | 15,305 | 15,131 | 15,148 |
| Shell commands | 26 | 26 | 19 | 20 |
| Model responses | 38 | 37 | 27 | 30 |
| Median elapsed seconds | 42.344 | 45.293 | 37.606 | 38.183 |
| Task ratios within native band | 6/6 | 1/6 | 1/6 | 2/6 |

All 24 submissions added tests, ran the requested suite, had formatted changed Go files and passed coordinator replay of their submitted suites. Paired proxy differences versus A, median and observed range in tokens, were B 0 [−2,831, +1,188], C −1,579.5 [−4,176, +520] and D −1,313 [−4,178, +821]. Leave-one-task-out total ratios were B 0.881–0.983, C 0.750–0.844 and D 0.775–0.881. These are sensitivity ranges, not confidence intervals.

## Interpretation

H1 falsified. B tied A on aggregate behavior. B fixed one literal-list case while missing the multi-zone unlimited sentinel that A handled. Explicit static analysis increased to six out of six. The paired sign test on passed checks gave one gain, one loss, four ties, p = 1.

H2 supported descriptively. C gained one check in each of five tasks over B and tied on the remaining task, two-sided sign p = 0.0625. Compared with A, C gained on four tasks and tied twice, p = 0.125. Misses declined from seven to two. The five additional passes over native were preserving commas inside YAML list entries, emitting one CSV scalar, exposing ordered error children, non-nil successful empty merges and retaining live maps. Twenty-eight checks passed in all four conditions. A single pass per condition cannot establish long-run reliability. See [case-level patches](artifacts/patches/) and the [rule definitions](artifacts/rules.json).

H3 falsified. D and C matched on every verdict, so the sign test has no non-tied pair. D used 1,334 more proxy tokens in total (+3.56%). Independently adding the visible example to each submitted production implementation would reject three native submissions and four Lite submissions. It would reject none from C or D. The examples can catch regressions even when their presence did not improve first-pass outcomes here.

H4 falsified. Relative to A, D used 18.11% fewer proxy tokens and still missed two historical caller expectations. C used 20.92% fewer. C's first responses consumed 845 more proxy tokens than A, followed by 27 versus 38 total responses. In CSV the corresponding shell command counts were three and nine. These diagnostics locate differences without proving that instructions alone caused the observed cost reduction.

## Contradictions and Supersession

Two limits checks failed in every arm. All four patches used go.yaml.in/yaml/v3, which is the direct dependency in the shared module metadata. The historical solution used gopkg.in/yaml.v3, listed as indirect in the provided module. The two Node types differ. The [consumer replay](artifacts/sensitivity.json) switched only the importing YAML package. All four patches passed with the newer package and failed with the historical one. The reference did the reverse. This is a fixture and historical-consumer compatibility effect. It does not justify counting four distinct validation logic bugs.

All four also implemented Set on a pointer. A value cannot satisfy the historical flag.Value assignment with that method set. Passing a pointer instead made all four compile and pass. The upstream reference passed both forms. Neither exact consumer contract was written into the task, the project guidance or the example. Removing the two affected probes as an exploratory calculation gives 29/34, 29/34, 34/34 and 34/34. Primary scores retain both.

The [supplementary test replay](artifacts/replay_tests.json) separately transplanted authored tests onto each upstream fix and its deliberate mutation. Only 12 of 24 suites passed unmodified on the upstream implementation. Those 12 caught their corresponding fault. The other 12 are unverified for mutation detection because they already rejected the reference. For example, some submitted tests required a cancellation behavior outside the historical merge change. This limits what passing agent-authored tests demonstrates. No changes to frozen criteria or supersession of previous runs.

## Boundaries and Extrapolation

This is a transfer test of the unmodified Lite template on a project absent from the earlier evidence, not a blind design test for C and D. Those notes and examples use knowledge of upstream changes. Model pretraining may include public code. Only historical package slices, shared dependency metadata and six distinct changes were tested. The source extracts omit wider consumers. Repetition, cache state, concurrency and task mix can change rankings. Different criteria measure different aspects of the same behavior. Misses are neither independent defects nor an estimate of production incidence. The standalone token estimate excludes CLI wrapping. The measured session proxy includes it but does not represent billing or policy authoring cost.

## Handoff

For Lite maintainers, prioritize short project-specific decisions that code cannot unambiguously settle. Include the project's actual verification command when explicit static analysis is required. Keep executable tests for externally consumed type signatures, serialization dialects and sentinel behavior. Do not automatically install a generic block or remove managed controls on this evidence alone. Confirm findings with independent tasks and version-matched dependencies before changing defaults.

## Artifacts

[Preparation and runner](artifacts/protocol/) contain cases.py, run.py, control.py, mutants.py and probes.py. [Source snapshots](artifacts/seeds/) and [reference production files](artifacts/refs/) come from github.com/grafana/dskit at the revisions in sources.json. The module metadata changes are recorded in cases.py. [License](artifacts/seeds/shard/LICENSE) covers upstream extracts. The [requests](artifacts/prompts.json), [Lite guidance](artifacts/lite.txt), [project note](artifacts/project.txt), [visible examples](artifacts/examples/), [positive and negative controls](artifacts/controls.json) and [mutant test logs](artifacts/mutants.json) document inputs.

[Job assignments](artifacts/jobs.json), [run log](artifacts/run.log), [observations](artifacts/observations/), [grader](artifacts/grade.py) and [audit](artifacts/audit.py) capture provenance and execution. Full CLI histories and authorization material are excluded. [Tokenizer](artifacts/size.cjs) and [sizes](artifacts/size.json) record the standalone cost estimate. [Consumer comparison](artifacts/sensitivity.py) and [test transplantation](artifacts/replay_tests.py) reproduce the supplementary diagnostics with offline Go dependencies.

In a disposable copy of artifacts run python3 -B analyze.py to regenerate summary.json and rules.csv from observations with [the scorer](artifacts/analyze.py). Run python3 -B display.py OUTPUT_DIR to render the [interactive template](artifacts/report.html) using the [renderer](artifacts/display.py). Use [check_report.py](artifacts/check_report.py) with an existing Chrome and Playwright installation to verify table filters, metric switches and desktop and mobile widths.
