---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-result
id: "BR-008"
suite_id: "B-002"
scenario_id: "BS-005"
title: "Unseen Go module replay with held-out developer regressions"
status: "sealed"
outcome: "inconclusive"
subject_revision: "sha256:546edef3d2511bd69cd4f8f604cfabd1bc2cef37e2c6443712217822bd2ea179"
harness_revision: "git:86a3d2343872b8f3cf51026fb0d7c1793897a747"
supersedes: []
manifest: "EVIDENCE_MANIFEST.json"
created: "2026-12-16T04:12:47Z"
updated: "2026-12-16T04:28:05Z"
author: "Codex"
owner: "RepoFoundry Maintainer"
completed: "2026-12-16T04:28:05Z"
executed_by: "Codex"
---

# Unseen Go module replay with held-out developer regressions

## Summary

The unchanged APM retriever could not classify any of the three MetricsQL requests. A separate Go variant, frozen before target inspection, completed six repairs and passed four strict evaluations. Both comparators passed the same four. No measured reduction in residual defects. The portable variant saved 53.2% of the specified token measure and 42.7% of summed time against full RepoHarnessKit. Against native Codex it saved 5.6% of tokens and took 6.7% longer. The joint verdict is inconclusive. All 18 turns completed.

## Revisions and Environment

The [version manifest](artifacts/protocol/revisions.json) identifies the local fork's historical parent and developer repair for each task. The Go module is github.com/VictoriaMetrics/metricsql. Only archived trees entered temporary workspaces. No current fork changes were used. [Environment](artifacts/environment.json) gives immutable inventories, harness settings, host, CLI and Build hook hashes. A is the parent alone. B adds native Codex adaptive RepoHarnessKit 0.15.5 with nine Specs. All six B sessions reached Build. C adds the portable lexical guide and public-test client to A. The unchanged BR-007 implementation is a separate compatibility probe. Its domain mismatch is not a failed model attempt.

All sessions recorded gpt-6.3-astra under Codex CLI 0.178.0-alpha.5 with medium effort requested. Vendored Go was necessary because older snapshots declared Go 1.13 and the offline module cache lacked their prior dependency. The initial cache-only setup error was resolved before any scored session. Go 1.25.4 compiled and ran the original and repaired suites. All B bootstrap previews were conflict-free and the three validations had zero errors and seven template warnings each.

## Procedure and Commands

The [frozen scenario](SCENARIO.md) and [transfer guide](artifacts/TRANSFER.md) specify setup. We exported independent one-commit projects from each parent and reserved the developer's later tests for grading. We ran protocol/score.py DIR and protocol/transfer.py DIR on private copies, then python3 -B protocol/run.py DIR CLI. Waves began at 04:12:50, 04:17:12 and 04:21:30 UTC on December 16, 2026. Each wave launched two triples with rotated arm order. No timeouts, coaching, replacements or exclusions. The 480-second cap includes retrieval and public checks. The coordinator used grade.py DIR on submitted copies and the hidden developer tests, then diagnostics.py DIR, relevance.py DIR, format_diagnostic.py DIR and summary.py. All scripts require Python 3.10 or newer. Run them on copies, never inside the sealed run.

Before scoring every parent passed its own tests and failed the later test suite. All fixes passed their later suite. During the experiment, candidates could see neither the later commit nor extra queries. All 18 passed the default Go suite on their submitted code and tests. We verified all input inventories, original workflow hashes, session log digests, eligible model IDs and lack of explicit held-out markers. Temporary login links and build caches were removed.

## Decision Rule

Each arm failed both repetitions of the same formatting contract. H1 held descriptively: no extra historical failures or guard regressions in C. All six pairs tied against each comparator, so H3's quality improvement prediction failed. A sign test on zero discordant outcomes is undefined. These ties do not establish non-inferiority outside this sample.

H2's directional token prediction held. Against B all six pairs favored C (two-sided sign p = 0.03125). Against A four favored C and two favored A (p = 0.6875). H4 held with six successful selected checks matching final production digests. The primary joint criterion requires evidence of quality and token improvements against both controls. It was not met. Outcomes are correlated within tasks and only three distinct repairs are represented.

## Raw Observations

Scores in this table use A / B / C order. Token usage is input less cached input plus output. Time is per session, in seconds.

| Task | Round | Strict pass | Tokens | Seconds |
|---|---|---|---|---|
| Constant folding | 1 | yes / yes / yes | 7,692 / 28,072 / 9,379 | 34.7 / 97.6 / 45.4 |
| Constant folding | 2 | yes / yes / yes | 7,781 / 29,341 / 9,036 | 39.1 / 92.1 / 36.6 |
| Quoted names | 1 | no / no / no | 38,723 / 56,947 / 37,078 | 174.5 / 259.8 / 235.3 |
| Quoted names | 2 | no / no / no | 35,166 / 66,243 / 30,837 | 147.1 / 299.9 / 145.0 |
| OR branches | 1 | yes / yes / yes | 25,067 / 57,224 / 24,719 | 136.8 / 256.5 / 113.9 |
| OR branches | 2 | yes / yes / yes | 28,811 / 51,477 / 24,213 | 118.4 / 206.9 / 118.2 |

| Arm | Input | Cached subset | Output | Uncached plus output | Sum seconds | Commands |
|---|---:|---:|---:|---:|---:|---:|
| A | 1,883,111 | 1,759,605 | 19,734 | 143,240 | 650.631 | 65 |
| B | 6,454,610 | 6,199,179 | 33,873 | 289,304 | 1,212.779 | 217 |
| C | 1,827,662 | 1,710,976 | 18,576 | 135,262 | 694.399 | 65 |

Median C minus A token delta was −996.5 (range −4,598 to +1,687), and C minus B was −23,784.5 (−35,406 to −18,693). Median time deltas were −1.13 s (−22.95 to +60.85) and −72.12 s (−154.92 to −24.45). Large formatting latency in the first C run raises its summed time above A. Counting cached tokens at full weight changes C's input-plus-output reduction to 3.0% against A and 71.5% against B. No billing or throughput inference. See [aggregates](artifacts/summary.json).

Every arm had six query mismatches in 32 target checks, all formatting, and zero failures in 16 guard checks. These are repeated probes, not six independent bugs. Per-task C token changes versus A were +19.0% for constant folding, −8.1% for formatting and −9.2% for filter branches.

## Interpretation

[Transfer probes](artifacts/transfer.json) show all legacy attempts stopped at unknown business domain. The new retriever used no MetricsQL lexicon. It returned five tests per task and in each case found the existing function to which the developer later added assertions. No top-five source candidate matched an existing production function modified by the corresponding patch. [Relevance data](artifacts/relevance.json) describe location overlap only. Before editing, every selected test was already green. Knowing which function to run supplied no missing expectations. All six portable sessions received exact guides and final matching feedback. The eight check calls are visible in the individual records.

The full arm recorded six handoff retries and four capsule budget errors. These diagnostics coexist with 217 completed commands in B and 65 each in A and C. They do not isolate the effect of any single workflow step. The 5.6% reduction against A was smaller than the 16.8% in BR-007. Project, workload, retriever and test backend all changed, so the two samples cannot establish a transferable percentage.

## Contradictions and Supersession

All six formatting repairs rendered the same first mismatching example without a space after a quoted name. The historical contract requires the space. Other byte differences involved multiline layout. The supplementary [format replay](artifacts/format-diagnostic.json) only changed that suite's exact text assertion to a diagnostic log, retaining repeat-format and parse-equivalence checks. Each submission logged three mismatches and passed the remaining checks. The unmodified parent still failed reparsing and the developer version passed with zero differences. This narrows the observed failure to formatting within the tested cases. It does not override the frozen score or prove semantic equivalence for untested inputs. No earlier run is superseded.

## Boundaries and Extrapolation

An unseen project for these retrieval rules is not necessarily an unseen public codebase for model pretraining. The curator saw the patches. Models had access to parent material only. Freezing was locally timestamped, not independently attested. The three tasks are not a random sample of engineering work. A single exact formatting contract drives all failures. No claims about production defect rates, other languages, databases, safety-sensitive changes or the value of governance beyond these tasks.

## Handoff

For a new project, measure whether selected tests distinguish the broken and correct behavior. A passing public test may lack the new contract. Evaluate change-sensitive checks separately before replacing a production workflow. No installation or release decision follows from this run.

## Artifacts

[Freeze record](artifacts/freeze) and [checksums](artifacts/checksums) bind [protocol files](artifacts/protocol/). [Control outcomes](artifacts/controls.json), [transfer outcomes](artifacts/transfer.json) and [environment](artifacts/environment.json) identify the workload. [grade.py](artifacts/grade.py) produced [observations](artifacts/observations/). [diagnostics.py](artifacts/diagnostics.py) generated [trace indicators](artifacts/diagnostics.json). [relevance.py](artifacts/relevance.py) and [format_diagnostic.py](artifacts/format_diagnostic.py) generated [function overlap](artifacts/relevance.json) and [diagnostic replay](artifacts/format-diagnostic.json). [review.py](artifacts/review.py) generated [diff hashes](artifacts/review.json). [summary.py](artifacts/summary.py) computes [aggregate data](artifacts/summary.json). The unfiltered CLI logs and trial copies are temporary private host data. The sealed evidence contains hashes and portable observations.
