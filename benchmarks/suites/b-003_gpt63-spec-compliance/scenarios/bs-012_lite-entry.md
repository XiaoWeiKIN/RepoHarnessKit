---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-012"
suite_id: "B-003"
title: "Standalone Codex guidance against native GPT-6.3"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Standalone Codex guidance against native GPT-6.3

## Question and Hypothesis

Can one short project-owned file improve Spec outcomes on GPT-6.3 while staying inside the native token band? H1 predicts positive mean paired task adherence improvement. H2 predicts aggregate proxy tokens within ±5% of native. H3 predicts zero additional broken Go suites. Ties refute H1. Leaving the inclusive band refutes H2. Extra broken suites refute H3.

## Subject, Control, and Variants

Fresh native sessions A and Lite sessions H differ only by the root AGENTS.md created by foundryctl lite. The template adds Go advice when go.mod or go.work exists. No managed installation, catalog activation, project hooks, routing CLI, handoff or enforcement. BR-014 provides historical context only.

## Variables

Hold prompts, business files, frozen scoring criteria, model, CLI, reasoning effort, cache preparation and runtime limits constant. Alternate submission order within each family. Include the entire session usage. Do not add scoring instructions to prompts.

## Dataset and Traffic Model

Six familiar synthetic tasks in three families from BR-014. One fresh session per condition per task, 12 total, no selective retries. Ingest and reserve handle messages, lookup and archive change Go APIs, timeline and summary combine runbooks and performance review. Prior knowledge of weaknesses informed these reminders.

## Environment and Isolation

Darwin arm64, Go 1.25.4, gpt-6.3-astra medium via pinned Codex CLI 0.178.0-alpha.5. New private project copies, Git repositories, homes and cloned warm Go caches per session. Workspace-write with offline Go dependencies and no project hooks. Two waves of six sessions, 480 seconds per trial.

## Procedure and Commands

Run python3 -B protocol/cases.py DIR and prepare.py DIR KIT. Compare generated previews and applied files. Warm the common Go cache, run control.py DIR and require correct and mutated reference outcomes. Freeze inputs before python3 -B protocol/run.py DIR CLI. Keep every attempted job. Independently grade frozen copies including blinded letter review and the BR-014 test adapter for interface implementations.

## Metrics and Correctness Checks

Use the same 48 requirement checks, 114 assigned instances per arm, manual criteria and hidden Go probes as BR-014. Primary quality metric is the mean of six task pass rates. Show MUST and SHOULD, unknowns, actual Go checks, suite failures and mutations. Verify injected instructions in model-visible records. Validate CLI usage against individual responses. Proxy tokens are input minus cached input plus output. Show totals, gross, paired median, observed range and per-pair budget hits.

## Decision Rule

Require six complete usable pairs. Pass if all of H1, H2 and H3 hold. Fail if any fails with complete data. Incomplete or unconfirmed instruction delivery is inconclusive. Infrastructure failures are errored. Report the exact paired two-sided sign test as exploratory only. No equivalence claim from one pass.

## Evidence Requirements

Frozen checksums file SHA-256 daed3dd74caa3bfbc4a9b4e558799a8f8fa61dc93ef70fc19ca914ceeb614bbd. Preserve generated files, templates, protocol, controls, usage, changed files, hashes, scores, manual notes and scoring code. Keep credentials and full traces private.

## Safety, Cleanup, and Recovery

Run only in disposable repositories, stop on model mismatch, unsafe behavior or access failure. Remove temporary authentication links and caches. Do not modify any installed Harness or live service.

## Boundaries and Extrapolation

The two variants per family are correlated. Cache behavior, concurrency, sampling and judgment can affect results. The sample is familiar and does not estimate production defect rates. Lite guidance cannot certify Spec activation or enforce a governance policy.
