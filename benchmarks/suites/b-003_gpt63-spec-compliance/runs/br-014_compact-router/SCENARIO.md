---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-011"
suite_id: "B-003"
title: "Batched candidate review with exact delivery and short receipts"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Batched candidate review with exact delivery and short receipts

## Question and Hypothesis

Can one complete candidate review, compact acknowledgments and exact raw capsule delivery reduce measured effort without losing adherence? BR-013 measured a 5.43x H/A token ratio despite short initial reminders, with 48 card calls across six new-version sessions. BR-014 is a new run with fresh controls. H1 predicts fewer total proxy tokens in H than B, falsified by a tie or increase. H2 predicts no reduction in mean task adherence versus B and no extra broken Go suites. A decline or additional failures refute it. H3 predicts H/A between 0.95 and 1.05 inclusive, falsified outside the band. H4 predicts every H task taking the governed path will use combined review. Missing review in such a session refutes H4.

## Subject, Control, and Variants

A is the clean BR-013 task. B uses the installed 0.16.0 Core 1.7.0 and Codex adapter 2.4.5. H uses 0.17.0 Core 1.8.0 and Codex adapter 2.5.0 upgraded in a disposable copy. Same locked catalog, AGENTS.md, native hooks and adapter script. Only the versioned Core, Codex engineering-specs Skill and Harness manifest differ between B and H. This is a bundle comparison. No isolated causal claim for one flag.

## Variables

Identical task seed, user text, model, reasoning, grade and runtime limits. Use real trusted project hooks with a dedicated writable turn-state directory for B and H. No forced governance mode or Spec selection. Preserve promotion, retries and generated verification commands. Distinguish prompt injection from activation and checked outcome. Do not count coordinator grading as agent action. Compare preflight Hook output to confirm the same reminder content in B and H. Observe actual mode, brief commands, output sizes and digests without using them as a compliance verdict.

## Dataset and Traffic Model

Reuse BR-012's six tasks, two variants per family, one fresh session per arm per task. Three families cover Go message handling, configurable client delegates, and a performance review with an operational diagram. Six matched triples, 18 sessions. Limit expensive real workflow calls to one pass, with no replacements or selective reruns. The two variants per family are correlated.

## Environment and Isolation

Same CLI SHA-256 as BR-012, gpt-6.3-astra medium, Darwin arm64 Go 1.25.4 and Python 3.10.4. New private homes, warm cloned build caches, offline Go, workspace-write. Six sessions per wave, 480 seconds each. Shared host contention, model variance and prompt caching remain uncontrolled.

## Procedure and Commands

Use private DIR with copies of both installed projects. Run python3 -B protocol/prepare.py DIR OLD NEW, cases.py DIR and preflight.py DIR. Confirm reviewed hook, adapter and both router hashes. Validate the upgrade on a separate installed copy and check router and hook digests against the reviewed files. Compare scenario inputs and controls with BR-012. Warm offline cache using the warm package and run control.py DIR, requiring both correct variants and precise error mutation detection. Freeze checksums before python3 -B protocol/run.py DIR CLI. Rotate all six submission orders over three waves of two simultaneous triples. Time from CLI start through exit including actual hook execution, excluding common staging, warmup and coordinator replay. Retain every attempted job.

## Metrics and Correctness Checks

Same 48 named checks and blinded artifact review criteria as BS-009. Grading uses gofmt, go test -vet=all -count=1, hidden API probes and agent test replays against the same five mutation types. Adapt interface-based test wiring without changing candidate implementation or criteria. Report pass / assigned, separate unknowns, MUST and SHOULD, and mean per-session rates as primary. Missing work is a failed delivery. Keep timeouts as incomplete, report partial grading separately. Inspect CLI records for actual model, hook context, activation, verification, handoff and retry indicators. Count input minus cached input plus output on completed turns. Include gross, cache, paired medians and ranges, ratios of sums and per-task budget hits. No estimated tokens for incomplete sessions.

## Decision Rule

Require six confirmed, isolated complete triples with usable usage. Primary optimization gate requires fewer total proxy tokens H vs B, two-sided exact sign p ≤ 0.05 on six token differences ignoring ties, non-decreasing mean task adherence, no additional broken Go suites and actual combined review for all governed H sessions. Fail for supported worsening, lost adherence, additional broken Go suites or use of an incomplete or unverified workflow. Otherwise inconclusive. Independently report the original ±5% target against fresh native A. Passing optimization does not imply native parity. Incomplete comparisons are inconclusive, infrastructure failure errored. No rule-level significance claims. Report any missing or truncated delivery evidence separately.

## Evidence Requirements

Frozen list SHA-256 241c593c5850f7686b709ee52fcd211abfb17a3127b8fdf3ba573d6ba5a600f7. Preserve workflow inventory, changed router bytes, commands, prompts, probes, seeds, transcript and output hashes, sanitized trigger diagnostics, session usage, changes, scoring code, reviewer notes and per-rule rates. Distinguish rollout evidence from rule adjudication.

## Safety, Cleanup, and Recovery

Local test copies only. Vet all hook commands against reviewed assets before invocation. No remote project, service or production change. Remove temporary credential links and caches. Keep private event logs out of evidence. Stop on unsafe effects, access or model failures.

## Boundaries and Extrapolation

This validates two concrete adaptive workflow versions on previously used synthetic tasks. One sample per condition per task cannot establish a stable token bound, general compliance, cost per subscription, or behavior on unseen work. A pass on a single observable does not certify a whole requirement.
