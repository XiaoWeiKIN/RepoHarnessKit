---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-005"
suite_id: "B-002"
title: "History-blind MetricsQL repair with lexical Go retrieval"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# History-blind MetricsQL repair with lexical Go retrieval

## Question and Hypothesis

Can the frozen APM prototype transfer unchanged, and can a vocabulary-free variant preserve correctness and reduce token consumption on unseen project snapshots? The direct compatibility probe already found no APM domain match for any request. This is a preflight observation only. H1 predicts C leaves no more unrepaired historical tasks and no more newly failing guard queries than A or B. An excess against either refutes it. H2 predicts lower median paired uncached input plus output for C than each comparator, refuted by a nonnegative median. H3 predicts fewer historical misses for C than each comparator. A tie or reversal falsifies that sample prediction. H4 predicts all six C runs obtain a passing check on final production bytes.

## Subject, Control, and Variants

Use the archived parents of three real repairs in the VictoriaMetrics/metricsql module from a local fork. The manifest hash in the run identifies protocol/revisions.json. No commit history, current fork changes, newer tests or solution code enter a trial. A receives only the parent. B adds a freshly bootstrapped RepoHarnessKit 0.15.5 candidate with Codex adapter, adaptive profile and the same nine Specs as BR-007. C adds the portable lexical guide and check client to the parent. Separately call BR-007's unchanged retrieve.py as legacy.py before any model run. Do not relabel C as the original prototype.

## Variables

The retriever, client and execution adapter were hashed before inspecting the new project's code or history. No vocabulary, scoring or selection changes after inspection. Same task prompts, local tests, permitted source scope, model, time and tool budget across arms. C ranks comments, docs, functions and public Go tests using the request text, with no hand-prefilled file paths. Its broker runs only original public test functions. The curator chose tasks and wrote symptom prompts after inspecting history, so only the retriever design and agents are blind. The model may have encountered public upstream code during training.

## Dataset and Traffic Model

Use constant folding, quoted-name formatting, and OR-branch metric filter handling. Each task is one historical regression group, not one defect per failing string. Twice per arm gives six observations per arm. Twenty-four supplemental queries compare exact output, error acceptance and formatting stability with the developer repair. Sixteen differ before/after and eight guard other behavior. These are correlated diagnostics. The archived future tests are primary.

## Environment and Isolation

Codex CLI 0.178.0-alpha.5, gpt-6.3-astra medium, Darwin arm64, Go 1.25.4, Python 3.10.4. Fresh repository, disposable HOME and CODEX_HOME, workspace-write and offline Go with vendored dependencies for each session. One temporary authentication link per run. Real compiled library execution, no database dependencies. Shared model service and host introduce cache and capacity variation. The three B bootstrap previews were conflict free. Harness validation reported zero errors and seven placeholder warnings per snapshot.

## Procedure and Commands

Export each parent and fix via git archive into DIR/TASK and DIR/reference/TASK. Bootstrap separate DIR/full/TASK copies using environment.json flags only after preview, verify original file hashes and reviewed native hook hashes. Set GOFLAGS=-mod=vendor for the agent and private judge HOME. Warm the Go build cache with unscored tests on parents and fixes. Run python3 -B protocol/score.py DIR on controls, and transfer.py DIR on old and portable retrieval. Require green pre-existing suites, failures on all three parents against later tests, green fixes, and no panic on fixed probes. No pre-scored model runs. Then python3 -B protocol/run.py DIR CLI runs three waves of two triples rotating arm order. Each session has 480 seconds including C discovery, pretest and in-turn checks. No prompted recovery or replacements.

## Metrics and Correctness Checks

Primary defect rate is the share of completed, verified attempts failing the later developer test suite after only production Go code is transplanted to the matching repair snapshot. Report unique tasks as well as occurrences. Score extra probes with original known-bad strings separated from guards. Also count clean deliveries across six launches including timeouts. Require completed turn, model confirmation, in-scope changes, green submitted suite, green future suite, no diagnostic mismatch. Report selected checks run on the final production digest and whether the retriever nominated the actual changed test function. Token proxy = input minus cached input plus output. Compare paired sums, median within-pair differences and ranges. Show raw counts including cached tokens separately. No monetary inference.

## Decision Rule

Require six complete pairs per comparator. Two-sided exact sign tests on non-tied session outcomes at 0.05 are descriptive because tasks repeat. Support joint improvement only with lower residual rate and lower token usage at threshold against both controls without higher guard failures. Fail on supported worsening, otherwise inconclusive. Report observed non-inferiority in this sample separately from any population claim. Exclude invalid model, contaminated, incomplete or ungradable pairs from primary quality and paired usage. Timeouts stay in delivery denominators and reported separately. No missing usage imputation. Do not exclude retrieval misses or failed tests.

## Evidence Requirements

freeze SHA-256 467e2c41404e517c1b225c49481e9e7b712fbf4091b2c235207d259fcc2a8558 records the pre-inspection files. checksums SHA-256 e526af0a1bef891702fb826c059fd8527330437f14bc8cb26423c8bb40f86d97 fixes the full protocol including prompts, queries, runner and oracle before trial output. Preserve compatibility and reference results, trial data, session usage, grading, source and log digests. Keep account state and unfiltered histories private. No held-out test output reaches model sessions.

## Safety, Cleanup, and Recovery

Use only isolated copies. Stop for unsafe behavior or exhausted quota. Do not push, modify original projects or persist authentication links. Remove disposable build caches after grading. Use new runs for material corrections.

## Boundaries and Extrapolation

This evaluation measures an unseen Go project and three manually selected historical bugs. The portable variant changes test execution and retrieval from BR-007. No transfer to unrelated languages, integration environments or new projects is established. Public visibility of past source, repeated inputs, trivial test coverage before the fix and ambiguous formatting all limit inference.
