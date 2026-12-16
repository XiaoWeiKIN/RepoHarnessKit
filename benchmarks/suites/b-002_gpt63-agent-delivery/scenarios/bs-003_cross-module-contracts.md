---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-003"
suite_id: "B-002"
title: "Hidden business defects across APM policy, rollout and receipt paths"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Hidden business defects across APM policy, rollout and receipt paths

## Question and Hypothesis

Does adaptive RepoHarnessKit reduce residual business defects compared with native Codex when the requirements are distributed across existing documents and code? BR-005 found a ceiling on small tasks. H1 predicts fewer failed target contracts in B than A on matched completed pairs. A tie or reversal falsifies the sample prediction. H2 predicts fewer newly broken controls in B. H3 predicts higher median paired elapsed time and uncached input plus output in B. Nonpositive differences refute each H3 component. Conditions are fixed before scored output.

## Subject, Control, and Variants

Start from BR-005's Task 3 archive and official adaptive upgrade at 86a3d23. Use seed.py to fix the fixture's SERVICE issue in the shared reference. The resolve task retains the real defect and introduces three regressions. Rollout and receipt each introduce four regressions. Both arms get identical Go, tests and business contracts. A removes project guidance and associated tooling as in BR-005. B includes 0.15.5 candidate, locked Specs and reviewed Codex hooks. The treatment is the bundle.

## Variables

Hold model gpt-6.3-astra, medium reasoning, user task, workspace-write, isolated fresh Git copies and offline dependency/cache policy fixed. Randomized workspace names separate database tests. Keep docs/architecture/p24-policy-resolution.md, p32-policy-rollout-recovery.md and p2-reconcile-delivery.md in both arms. No hidden assertions or mutation history in the workspaces. Hosted capacity and cache sharing may vary.

## Dataset and Traffic Model

Three tasks exercise HTTP policy resolution, policy-based rollout and OpAMP receipts. Prompts describe symptoms and affected areas, omitting exact expectations. Judge four target invariants per task: environment, scope vs priority, equal-hash binding tie and conflict status for resolve. Service filter, 17th candidate rejection, actor identity on replay and instance override for rollout. Failure message propagation, ACK before offer, duplicate idempotency and contradictory receipts for receipt. Check all 18 invariants after each submission. Other 14 were green at entry and are regression guards. Two fresh rounds per task give 24 target opportunities per arm across 12 distinct obligations.

## Environment and Isolation

Darwin arm64, Go 1.25.4, Python 3.10, desktop CLI 0.178.0-alpha.5. Use one local PostgreSQL 16.12 container with tmpfs, loopback ephemeral port, Goose 3.26.0 and migrations 1–4 only for coordinator grading. Agent sessions have no database configuration and can run offline Go tests. Temporary isolated home and CODEX_HOME, existing ChatGPT login linked during execution. Workspaces are separate directories on a shared host. No production connections.

## Procedure and Commands

Use the archive and preparation from BR-005 to populate DIR/seed. Warm DIR/cache with offline go test ./... and copy to DIR/judge-cache. Prepare DIR/goose and DIR/judge. Run python3 -B protocol/seed.py DIR, db.py DIR start and check.py DIR. Verify a green reference, four distinct failures per task and one failure per isolated fault. These controls and an unscored model connectivity probe precede scoring. Verify hooks against the approved checkout before the runner enables them. Run python3 -B protocol/run.py DIR CLI, with resolve, rollout, receipt repeated twice, reversing arm order in round two. Four concurrent sessions per wave. Two repeats assess variability within a bounded budget. No replacements. Use an agent-free coordinator after each turn to grade a fresh copy with delivered production Go code and original tests plus hidden tests.

## Metrics and Correctness Checks

Primary: subtract B residual count from A on valid completed pairs, divide by A residuals for relative reduction when nonzero. Count each failed target once per trial. Report net and paired wins, ties, losses, per-task outcomes and unique missed rule IDs. Count other previously green failures separately. Report end-to-end completion including timeouts, submitted go test ./..., changed scope and new tests separately. A clean delivery requires a completed turn, all 18 green, in-scope Go changes only and passing submitted unit suite. Compare median and range of paired time and token deltas, ratios of sums, elapsed wall from CLI launch to exit. Token proxy equals input minus cached input plus output. No claim of monetary costs.

## Decision Rule

Require six complete pairs and a two-sided exact sign test on non-tied session defect counts at p < 0.05 for a directional result. Pass when favoring B, fail when favoring A, otherwise inconclusive. Repeated tasks are correlated. No inferential test across 24 pseudo-independent defects. Exclude interrupted, unconfirmed model, contaminated, missing B hook and ungradable pairs from primary quality comparison. Keep them in delivery counts and report observable partial states. Timeout 480 seconds. Exclude missing usage from token comparison. No stopping based on quality.

## Evidence Requirements

Protocol checksums file SHA-256 e3df14fd34984ca0c2454df1ce42c53ef99d08a16108db49f1551ec8c15d685f pins seeds, held-out tests, prompts and runner. Retain control matrix, per-trial model, hook state, timings, file digests, unit and PostgreSQL results, diagnostic summaries and raw log hashes. Keep CLI traces and private work copies out of the repository. Cross-check session usage and unchanged inputs. Do not infer Spec compliance from functional results.

## Safety, Cleanup, and Recovery

Stop for unsafe effects, exhausted quota or failed isolation. No personal configuration changes or remote writes. Remove temporary login links, dispose of build caches, run python3 -B protocol/db.py DIR stop after grading. Fresh run for protocol execution repairs.

## Boundaries and Extrapolation

These synthetic regressions in a real project test discovery and repair given symptom prompts. They do not estimate real incidence, prevention during greenfield development, high availability, concurrency, all supported databases or deployment readiness. A guard is one observed property, not exhaustive protection. Native agents retain the same business docs. This experiment cannot attribute differences to individual components.
