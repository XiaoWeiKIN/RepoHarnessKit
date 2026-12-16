---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-009"
suite_id: "B-003"
title: "Target only high-yield obligations within the native token band"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Target only high-yield obligations within the native token band

## Question and Hypothesis

Can a smaller set of reminders keep the same checks above native quality while fitting the observed ±5% token band? BR-011 first nine completed pairs used 67,645 versus 56,782 proxy tokens. That exploratory signal and the observed missed obligations motivate this separate follow-up. Run only if BR-011 finishes outside the band. The earlier tasks, probes, criteria and model are reused. No new data enters BR-011. H1 predicts a higher mean per-trial pass fraction. A tie or decline refutes this sample prediction. H2 predicts total H/A tokens in [0.95,1.05], falsified outside. H3 predicts at least equal mutation detection, falsified by fewer detected mutations.

## Subject, Control, and Variants

Use the 9 managed Specs and all 56 IDs in the installed APM catalog 1.9.0 at b0719f806615c0bb4f3d496931f14b6dc29df7e6. Verify requirement block hashes against the installed index. A uses native Codex. H uses one short AGENTS.md projection per task family from rules.py. Both get the same code and local contracts. Selection and Chinese summaries are hand-curated before execution. The primary comparison measures this compact intervention, not the standard router, hooks, retrieval quality or all clauses. Do not pool prior full Kit results. Use 11 targeted rule projections in place of the broad guide. Keep the compact testing advice and discourage repeated tool output. No pass credit for seeing a reminder. This follow-up estimates bundle effects on previously seen tasks.

## Variables

Hold user prompt, source tree, reasoning, offline environment and test facilities constant within pairs. Only the project instruction changes. Confirm exact guide visibility in session input. An explicit brevity request and a compact tip on combining vet and test is included. Related checks can overlap. Shared host load, model variability, cache reuse, manual judgment and prompt-specific ceilings may affect results.

## Dataset and Traffic Model

Repeat each of the same six BS-008 tasks with one fresh native session and one fresh guided session, 12 new sessions in total. The reduced sample is a budget-constrained follow-up on familiar tasks. It estimates no within-task repeatability on its own. Two structurally related problems per family.

## Environment and Isolation

MacOS arm64, Go 1.25.4, Python 3.10.4, CLI 0.178.0-alpha.5 gpt-6.3-astra medium. Six concurrent sessions per wave, workspace-write with isolated one-commit workspaces, private home and cloned warm Go caches. No service, database or production data. Record elapsed monotonic seconds including H generation and excluding common workspace preparation and grading.

## Procedure and Commands

Prepare DIR/protocol and verify checksums. Generate catalog.json with catalog.py MANAGED_DIR, checks.json with rules.py and seeds with cases.py DIR using python3 -B. Warm DIR/cache with the standard packages. Reuse the verified BS-008 reference controls with identical source and test hashes. Require all four reference implementations to pass, and four controlled error-identity losses to fail TestError alone. Run python3 -B protocol/run.py DIR CLI. Two waves of three pairs alternate arm submission order by task. Each session gets 300 s. No retries, no replacing poor samples. Grade pristine copies after execution, outside the session. Review shuffled artifacts with arm and task-run identifiers withheld in the review input. Reviewers may infer treatment from style. Preserve the written criteria and review notes.

## Metrics and Correctness Checks

Freeze checks.json before scoring. A rule opportunity is one applicable requirement ID per session. Each ID is assessed on the named obligation only. Score pass, fail or unknown, with unsupported or untriggered IDs marked not tested. Report pass / assigned with unknowns explicit and a sensitivity excluding unknowns. Compile failures on the required API fail the affected behavior checks. Preserve non-completion as missing. Group by Spec and requirement, show MUST and SHOULD separately and tag direct guidance versus incidental observations. Instrumented hidden Go tests cover field validity, call suppression, ordering, compatibility and delegate errors. Use gofmt -l, go test -count=1 -vet=all ./..., command traces and authored-test mutations. Require pristine green tests and a failed assertion on the altered implementation for detection. Build failure is unverified. Inject a wrong numeric mapping and a rejected-input side effect for boundary tasks. For client tasks inject swallowed delegate errors, silent capability absence and an accepted invalid combination. Review naming, scope, duplicate behavior and documentation against the frozen checklist. No points for listing IDs.

Primary quality metric is the mean of per-session pass fractions with unknowns contributing zero confirmed passes. Aggregate tokens are final turn input minus cached input plus output, without padding or post-selection. Report gross tokens and paired median/min/max and band counts. Timing and mutation sensitivity are secondary. Carry over the BS-008 delegate adapter when the candidate uses an interface. This isolates the named-function rule while retaining the initial compile result for review.

## Decision Rule

Require six confirmed pairs with valid model, isolation and usage. Compare H vs A by a two-sided exact sign test on the six task pairs, ignoring ties, alpha .05. Pass only on observed higher quality with p ≤ .05, token ratio within 0.95–1.05 and no extra failed Go suites. Fail outside the cost band, on additional broken suites or supported worsening. Otherwise inconclusive. Incomplete measurements are inconclusive, infrastructure failure errored. Interpret the sign test cautiously given three related families. No rule-level significance claims. Preserve checks with no denominator.

For operational triage, flag projected obligations with net gain of at least two passes and no missing checks for priority retention, and any net regression for review. Equal perfect outcomes are candidates to move out of default context while retaining enforcement. Other outcomes need further evidence. No automatic deletion or causal attribution to a single clause.

## Evidence Requirements

Frozen protocol checksum list SHA-256 c07ebf8da38e4621dc5279917bbec9820b9d6732559da4682fefb45c61660a53. Keep prompts, generated seeds, guide texts, pinned catalog mapping, checks, timing, model/usage and transcript digests, patches, replay outcomes, anonymized review and aggregation. Do not store private session logs with portable results.

## Safety, Cleanup, and Recovery

Use disposable local projects only. Remove credential links on every exit. Stop on authentication, quota, or isolation failures. Clean temporary caches. No original project commits, deployments or remote writes.

## Boundaries and Extrapolation

This sample estimates behavior on narrow, synthetic obligations. Several checks measure different facets of one behavior. Family variants share a contract. Catalog selection is provided in advance. No inference about full-router enforcement, universal Spec adherence, other languages or billing. The budget is an aggregate observed gate rather than a per-turn token cap.
