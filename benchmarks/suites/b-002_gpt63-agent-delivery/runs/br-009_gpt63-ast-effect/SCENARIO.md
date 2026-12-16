---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-006"
suite_id: "B-002"
title: "Go AST and runtime path retrieval with test effectiveness checks"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Go AST and runtime path retrieval with test effectiveness checks

## Question and Hypothesis

Does runtime path evidence plus regression checking improve the lexical workflow? H1 predicts fewer historical misses for D than C. H2 predicts lower median paired uncached input plus output for D than C. H3 predicts more submissions whose own tests fail by assertion on the parent and pass after repair. A tie or reversal falsifies the respective sample prediction. A is a descriptive reference. Localization is a separate deterministic diagnostic performed before agent scoring. The known BR-008 tasks moved from 0/3 to 2/3 top-five hits in calibration. Three additional retrieval-only checks moved from 2/3 to 1/3. Do not reinterpret either subset as prospective model outcomes.

## Subject, Control, and Variants

Use BR-008 historical MetricsQL snapshots and acceptance tests. A is native Codex. C uses the lexical retriever and original public tests as in BR-008. D uses the same test selection plus Go AST function and branch instrumentation in a disposable copy, observed root-package call stacks, paired reproducers, and a check of submitted tests on old and new implementations. No heavy workflow arm. The bundle changes guide contents, execution and verification together. Do not attribute D results to a single component.

## Variables

All arms receive identical symptom descriptions and paired reproduction and control inputs. Retrieval uses the original symptom text, D additionally runs the examples. The curator wrote the public examples after seeing BR-008. Do not expose repair revisions, held-out queries, test changes, grading keys, implementation locations from later commits or their expected formatting. The coordinator alone sees future tests. No additional model calls for retrieval. Cache reuse, host load and model variance can affect results.

## Dataset and Traffic Model

Three repairs (constant folding, formatting and OR filters), two repetitions, three arms. Two example pairs per task. The supplementary timestamp, ifnot and interval cases were selected for location diagnostics after freezing the ranking code. They exercise different public APIs and are not extra agent runs. For each of six tasks separately determine which pre-existing function bodies the later commit changed, matching file, receiver and name. Report top-1, top-5, precision and recall, excluding newly added functions. Location candidates reflect executed root-package functions only. A patch is an imperfect proxy for all valid solutions.

## Environment and Isolation

Darwin arm64, Go 1.25.4 with vendored dependencies, Python 3.10, Codex CLI 0.178.0-alpha.5, GPT-6.3 Astra medium. Per-trial fresh one-commit Git projects, isolated home, workspace-write, offline builds and cloned warm caches. Coordinator uses temporary copies. Go AST probes contain explicit entry and exit hooks and branch counters. Reproduction is single-threaded and bounded to the tested root package. The stack is not a full static graph or evidence about arbitrary inputs.

## Procedure and Commands

Export protocol/revisions.json parent/fix pairs into DIR/TASK and DIR/reference/TASK, set vendor mode in private judge HOME and warm DIR/cache and DIR/judge-cache. Compile go build -o DIR/index protocol/index.go. Run python3 -B protocol/score.py DIR, preflight.py DIR and locate.py DIR. Extra revision pairs are under DIR/extra/TASK/{seed,fixed} with pins. Validate instrumentation against plain execution on all six public examples and controls, green public tests on each known-bad parent, failing symptom cases and green repair controls. All were checked before scoring. Run python3 -B protocol/run.py DIR CLI. Use three waves of two triples rotating all six arm orders. Each trial's 480 s includes its setup for retrieval, tracing and live checks, excluding shared warmup and common project preparation. No replacement attempts.

## Metrics and Correctness Checks

Primary endpoint is developer regression-suite failure after transplanting only production changes into the corresponding later revision. Secondary metrics include the same 24 differential queries as BR-008, initially green guards, accepted deliveries, all-arm test discrimination, command count, paired elapsed seconds and tokens. Clean delivery requires a confirmed completion, in-scope Go edits and passing submitted, developer and differential checks. Test discrimination requires a submitted test change, observed failing test and diagnostic line on parent, and green submitted suite. An unbuildable test is unverified. This does not prove the new test captures every intended rule. All evidence checks use the final work copy. Token proxy is uncached input plus output. Show cached totals separately, medians and ranges of paired differences and ratio of sums.

## Decision Rule

Require six complete C/D pairs, two-sided exact sign tests on discordant session outcomes at 0.05, both fewer misses and lower tokens, with no extra guard regressions, to claim joint improvement. Fail on supported worsening, otherwise inconclusive. Test discrimination, localization and A contrasts are descriptive. Treat correlated repeats as repeated tasks. Keep timeouts as incomplete deliveries, record partial results separately, exclude unconfirmed or contaminated, incomplete or ungradable pairs from primary comparison, omit incomplete token pairs. Missing D verification stays in the sample. Do not revise ranking or retry based on outcomes.

## Evidence Requirements

The frozen protocol checksums file has SHA-256 d556c87092d0d2588ab03c48af0a03e42a1e3ca041658090f1164923b810827b. Preserve the earlier ranking hashes, function and stack evidence, selection, before/after validation, trial usage and log digests, all held-out results and failure cases. Never count preflight, check replays or repeated public samples as additional agent trials.

## Safety, Cleanup, and Recovery

Run only isolated source copies. No installation, commits to original projects, remote pushes or deployment. Stop on unsafe effects, failed isolation or exhausted quota. Remove auth links and disposable build caches after verification. Keep private session histories outside portable artifacts.

## Boundaries and Extrapolation

This is an in-sample workflow comparison on one known project, not a new blind transfer evaluation. Six supplemental or primary location cases do not estimate general accuracy. Reproductions come from a human curator, not automatic understanding. Exact formatting can dominate the historical verdict. Exclude changes to production policy, claims about generic Go coverage, safety or subscription costs.
