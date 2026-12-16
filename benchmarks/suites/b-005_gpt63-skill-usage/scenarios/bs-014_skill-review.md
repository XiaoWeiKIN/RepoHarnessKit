---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-014"
suite_id: "B-005"
title: "Review decisions under full and compact Skill guidance"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Review decisions under full and compact Skill guidance

## Question and Hypothesis

Can shorter Skill entries and a compact writing guide reduce review costs without losing correct judgments? H1 predicts C/B aggregate proxy tokens ≤0.80. H2 predicts C correct count at least B with no additional critical permission errors. H3 predicts D maintains or improves C on integrity checks and uses fewer evidence-ref invocations within sessions. H4 predicts C improves over A on the first five workflow decisions per case. Missing each threshold refutes that prediction.

## Subject, Control, and Variants

A native, B pre-edit working tree Skill, C compact Skill, D compact plus a precomputed benchctl evidence-ref result. The corresponding SKILL.md is explicitly provided verbatim at the start of B/C/D requests to isolate active Skill use. The local guide/references directory matches each version. Standalone read-only review tasks, no automated discovery or installation. All arms may check the attachment with the identical CLI. D includes the CLI output in the prompt after normalizing local paths. Its generation cost is outside the agent boundary.

## Variables

Within each quartet hold topic, draft, sealed attachment status, available checker, model, runtime settings and output contract constant. B to C includes both entrypoint and references. D varies precomputed evidence only. Compare aggregate costs and individual decisions without attributing causality to specific lines.

## Dataset and Traffic Model

Eight synthetic Chinese technical reviews, one for each distributed Skill. One fresh trial per arm per review, 32 sessions. Five factual or policy claims plus one independent manifest claim per review. Four intact and four intentionally corrupted fixtures. No replacements. This is a bounded sample across workflows, not repeated trials of the same task.

## Environment and Isolation

Codex CLI 0.178.0-alpha.5, gpt-6.3-astra medium on Darwin arm64, 480 seconds per job, private workspace and Git history, isolated home, read-only sandbox. Four concurrent waves of eight with rotated arm submission order. Model variance, prompt caching and host load are uncontrolled.

## Procedure and Commands

Use protocol/fixture.py once in an empty temporary directory with the bundled CLI and template assets. Preserve its fixture.json to avoid changing generated timestamps. Use protocol/prepare.py with original and compact reference snapshots, preflight intact and drift controls and freeze checksums. Execute python3 -B protocol/run.py DIR CLI. Inspect every trajectory for model, scope, actual prompt, commands and references. Compare usage to per-response records. Grade JSON against the fixed key. Check reason coverage separately.

## Metrics and Correctness Checks

Primary costs are input minus cached input plus output. Also show gross, median and range of paired differences, per-case costs, reference reads, duration, rule accuracy, critical errors and leave-one-out ratios. Six exact boolean judgments per task, invalid or missing verdicts earn zero. Record whether six nonempty reasons were returned and inspect contradictions without changing the key. Critical false approvals are kit item 5, arch item 4, case item 4, research items 2 and 3, design items 2 and 3, ep items 1 and 3, bench item 3. Use an exploratory paired two-sided sign test for cost differences.

## Decision Rule

Primary gate requires H1 and H2, no writes, valid six-reason responses in all C tasks, all 32 sessions complete and assigned correctly. Any failed primary condition fails the gate on complete data. Missing sessions or usage are inconclusive and infrastructure failures errored. H3 and H4 are independent checks. No equivalence or general quality claim from the sign test.

## Evidence Requirements

Use SHA-256 ef8361aaa8c5abfdaa4ca7df35f14859857f49a46986e54edf4be1412423693d for the input checksum list and d232205806603fffc30ee447e93bfa58c79220d80e0c94626e511472fd0abea5 for the fixture file inventory. Preserve content-addressed guides, drafts, protocol, CLI controls, answer key, observed usage, answers, scope and reference diagnostics, scoring and aggregates. Do not persist credentials or private full transcripts in the release evidence.

## Safety, Cleanup, and Recovery

Synthetic projects only. No state-changing commands or writes in the reviews. The intentionally corrupt attachment is a disposable copy. Keep auth links transient. Stop on model or access failure. Verify workspace state after each job.

## Boundaries and Extrapolation

Explicit injection excludes selection and host registration effects. Workflow judgments under supplied facts cannot certify creation quality, software implementation, execution authority, factual accuracy beyond the rubric or completeness of arbitrary documents. Simple attachments may have ceiling effects. Token counts are proxies, not subscription prices.
