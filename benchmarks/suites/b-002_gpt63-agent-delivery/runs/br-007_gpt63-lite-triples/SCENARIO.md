---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-004"
suite_id: "B-002"
title: "Compare native, full and lightweight workflows with live PostgreSQL feedback"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Compare native, full and lightweight workflows with live PostgreSQL feedback

## Question and Hypothesis

Does the lightweight bundle reduce residual defects AND uncached input plus output relative to full adaptive RepoHarnessKit? H1 predicts fewer misses than B. H2 predicts lower token use than B. Ties or reversals falsify the corresponding directional prediction in the sample. H3 predicts all six C sessions will have a successful selected PostgreSQL check on their final production source. Any missing or stale check refutes H3. Compare C to A descriptively. BR-006 exposed the receipt drift miss. This follow-up reuses the same known tasks. Public retrieval and DB probes on seeds and reference are exploratory preparation only.

## Subject, Control, and Variants

Use the same archive, candidate checkout and fault construction as BS-003. A removes workflow-specific material and retains business docs and tests. B keeps the complete adaptive project, native hooks and Specs. C starts from A, adds generated AGENTS.md with exact repository excerpts and selected public test names, locations, messages and actual pre-edit PostgreSQL outcomes. C also provides python3 verify.py to run those original tests again against current implementation files. This tests the combined intervention including access to live DB feedback. The experiment cannot isolate removing guidance, retrieval, or database effects.

## Variables

Identical source, docs, user task, suffix, reasoning, clock cap, permissions and offline dependency policy within each triple. A and B have normal local tests and no live DB feedback before delivery. All receive the same coordinator grading. The C index uses manually authored APM term families, lexical path and line ranking and deterministic budgets. No hidden test names or outcomes enter the agent context. No additional LLM calls for retrieval. Pilot calibration corrected a false match of ACK inside rollback before freezing.

## Dataset and Traffic Model

Three cross-module tasks times two fresh repetitions times three arms, 18 sessions. Each starts with four broken contracts. There are 12 distinct seeded defects, one original and 11 constructed, repeated twice per arm. The 18 hidden checks include 14 initially green guards on each task. Use identical BR-006 probes and old public suites. Selected public tests can overlap the business behavior checked by the hidden probes. Report this as in-sample repair.

## Environment and Isolation

Codex CLI 0.178.0-alpha.5 with gpt-6.3-astra medium, workspace-write, fresh Git roots and home directories, no shared conversation. Darwin arm64, Go 1.25.4, Python 3.10.4. The coordinator uses temporary PostgreSQL 16.12 and Goose 3.26.0 on loopback for grading and fresh per-check databases for C. Only coordinator processes receive the temporary DSN. The broker runs fixed test names, reads no agent-supplied commands and copies production Go sources into a clean test tree. Shared host, service capacity and caching may affect latency.

## Procedure and Commands

Reproduce BR-006 preparation in private DIR with archive f.tar.gz, upgraded seed, warm Go cache, judge, judge-cache and pinned goose. Run python3 -B protocol/seed.py DIR, protocol/db.py DIR start and protocol/check.py DIR. Require pass on reference, four misses per task and one failure per isolated fault. Confirm selected public suites pass on reference and client reaches the broker. Compare hooks and router hashes to the reviewed checkout before enabling project hooks. Run python3 -B protocol/run.py DIR CLI. Use three waves of two concurrent triples. Rotate all six arm orders. Each launch gets 480 s, including C retrieval, pretest and interactive checks, excluding common directory preparation and final independent grading. No model reruns or early stopping for quality.

## Metrics and Correctness Checks

Per arm count remaining target defects out of 24 and new guard failures out of 84. Per matched session report B minus C misses and reduction relative to B if its denominator is positive. Require pristine hidden tests against delivered production code. Also grade unchanged eight public PostgreSQL contracts on all arms. Count a clean delivery on completed turn, valid model, in-scope Go changes, passing submitted go test -count=1 ./... and 18 green hidden checks. Measure session command count, elapsed seconds and CLI input minus cached input plus output including all feedback. Report ratios of sums and median paired differences with range. Also report total input, cached input and output separately. Record C test selection, before and after states and digest match to delivered source. Do not count a green public check as full acceptance.

## Decision Rule

Require six valid B/C pairs for the joint outcome. Use two-sided exact sign tests on non-tied paired residual counts and token counts separately at 0.05. Pass only with statistically supported reductions in both and no increase in guard failures. Fail on supported worsening on either. Otherwise inconclusive. With six pairs any significance requires very consistent differences. Repetitions share tasks, so tests remain descriptive. Do not use 24 defects as independent trials. Retain timeouts as undelivered. Exclude incomplete or unconfirmed model, missing B hooks, contamination or ungradable pairs from quality comparison. Report missing usage without imputation. Missing C post-check stays in the comparison. No replacements.

## Evidence Requirements

Checksums SHA-256 16afa24383a4dcbd70bd9699c384761f7877e5672b544ac07c0f9875026f410b pins protocol files, broker, retriever, prompts and controls. Save per-attempt logs by digest, model, token counters, evidence of real test execution, independent controls, diagnostics and outputs. Retain complete raw histories and work copies privately on host. All scripts for summaries are replayed on copies to avoid changes after sealing.

## Safety, Cleanup, and Recovery

Stop on unsafe operations, broken isolation or exhausted quota. No production access, upstream changes or personal configuration edits. Delete temporary login links, dispose of build caches and remove the benchmark-only PostgreSQL container with db.py DIR stop. Preserve failed trials and use new runs for corrections.

## Boundaries and Extrapolation

A prototype on a known Go project, not a generic router or evidence of production reliability. No attribution to individual components, no cross-model claim, no comparison of billing. Reused failure cases and domain tuning constrain generalization. Real database feedback in C differs from the shared independent acceptance checks.
