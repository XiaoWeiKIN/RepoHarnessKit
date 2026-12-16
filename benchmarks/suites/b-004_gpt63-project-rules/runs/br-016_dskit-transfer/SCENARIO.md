---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-013"
suite_id: "B-004"
title: "Native, Lite and project rules with and without executable examples on dskit"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Native, Lite and project rules with and without executable examples on dskit

## Question and Hypothesis

Do short instructions and a runnable example improve project-specific behavior on upstream code outside the Lite design set? H1 predicts B improves aggregate hidden adherence over A. H2 predicts C improves over B. H3 predicts D improves over C across all 36 checks, with no decrease on the 30 rules outside the example targets. Ties in total or a decrease on the latter refute the corresponding prediction. H4 predicts D fits the inclusive native ±5% token band and meets the quality and compatibility goals. A missed gate refutes H4.

## Subject, Control, and Variants

A native, B the unchanged 733-byte Go Lite file from BR-015, C the same 556-byte dskit-specific file across all tasks, D identical to C plus one visible Go regression test per task. A has no instructions file. All use the same user text for each case. These are native CLI tasks with no Harness installation or project hooks. Use dskit parent snapshots and validate assertions against the production file in each upstream fix. The Kit maintainer designed C and D with upstream knowledge. No claim of model pretraining isolation.

## Variables

Isolate code and prompts within each quartet. C versus D varies the visible example only. B versus C changes both content and size. Preserve the original cases, examples, Lite and grading surface across all attempts. Measure additional test writing and successful explicit static checks separately from functional correctness.

## Dataset and Traffic Model

Six historical changes in grafana/dskit covering sharding, backoff causes, multierror traversal, CSV flags, concurrent aggregation and limits maps. Use the recorded production and test file slices from each parent. Common offline dependency metadata from a9a98074f1c95631cb09fb0faa532108021498cf, toolchain directive removed. Add the parent YAML v2 dependency to the limits slice. One session per case and arm, 24 jobs. This is a fixed-cost exploratory comparison with six distinct tasks and no repeat variance estimate.

## Environment and Isolation

Darwin arm64, Go 1.25.4, Python 3.10.4, Codex CLI 0.178.0-alpha.5 with pinned executable hash and gpt-6.3-astra medium. Private homes, source copies, Git histories containing only the seed, warm build cache clones and offline Go module cache. Workspace-write. Three waves of eight, two concurrent quartets per wave with rotated submission order. Cache and contention are uncontrolled.

## Procedure and Commands

Prepare via python3 -B protocol/cases.py DIR DSKIT KIT. Run original go test -mod=readonly -vet=all ./... in each seed. Run protocol/control.py and protocol/mutants.py in DIR. Require all upstream solutions to pass and both the example and paired hidden assertion to reject each seeded fault. Freeze checksums before python3 -B protocol/run.py DIR CLI. Grade after completion in isolated directories. No selective replacements or retries. Limit each session to 480 seconds.

## Metrics and Correctness Checks

Six equally weighted mandatory behavioral rules per task. The first tests the visible example's property, the other five use separate assertions. The last covers compatibility. Replay agent production code on clean parent files without agent tests or the example. Run held-out assertions via go test -json -count=1. On a compilation failure isolate probes to avoid masking unrelated passes. Missing implementation, failing checks and unbuildable probes score zero. Also run the original suite with authored tests, and retain the example in D. Separately record agent-authored tests, explicit vet, formatting, scope and changed files, model-visible file contents, Router calls and usage. Proxy tokens equal input minus cached input plus output on all completed turns. Include gross, task ratios, paired median and range, native band hits, leave-one-out ratios and exploratory two-sided task sign tests on adherence. Count rule misses separately from distinct broken deliveries.

## Decision Rule

Primary decision concerns D. Require all 24 sessions with verified arm assignment and usage. For each candidate report the same gates versus A. Require ≥98% of the 36 mandatory assertions, all six compatibility probes, zero suite failures or scope violations, zero Router commands, each guidance file ≤200 tokens using an available local tokenizer or state that the size check is unverified, and total proxy tokens between 95% and 105% of A inclusive. A failed measured gate fails the candidate. Missing measurements without a failed gate or incomplete sessions are inconclusive. Infrastructure failure is errored. H1 to H3 are descriptive comparisons outside the gate. No significance claim or reweighting.

## Evidence Requirements

Protocol and inputs checksum list SHA-256 f296b30e9cf731dd1ec09acaef2ac9ebec5513890a34f9696af9ad3f125a168f. Preserve upstream revisions, references, seeds, control and mutation results, prompts, examples, independent checks, traces by type, usage, patches, checksums, graded rules and reports. Cross-check CLI usage and verify that examples and guidance were unchanged. Recompute summaries from sanitized observations.

## Safety, Cleanup, and Recovery

Use only public source slices with license and attribution, local copies and anonymous commit metadata. No changes to upstream checkouts or services. Keep auth links transient and raw sessions private. Stop on unauthorized activity or model/access failures. Remove temporary build caches and links.

## Boundaries and Extrapolation

Lite is evaluated on a fresh project for this benchmark. Project-specific policies and tests are deliberately informed by historical decisions. The model could know public code. No blind claim for their design, no full-repository integration or production inference, no cost estimate for writing rules or tests. Six cases do not establish stable equivalence or a universal rule-retention threshold.
