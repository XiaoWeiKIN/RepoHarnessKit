---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-007"
suite_id: "B-002"
title: "Business decisions absent from code under a five percent token band"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Business decisions absent from code under a five percent token band

## Question and Hypothesis

Can a short, current business decision selected by operation reduce hidden rule failures with total uncached input plus output within ±5% of code-only native Codex? H1 predicts fewer failures in H than A. A tie or increase falsifies H1 in sample. H2 predicts a ratio in [0.95,1.05], falsified outside either boundary. H3 predicts fewer failures in H than B with the same records available. A tie or reversal falsifies this descriptive prediction. H4 predicts more rules correctly implemented in both policy versions in H than A. A tie or reversal falsifies H4. BR-009 motivated the question, with unchanged strict errors on different tasks. No agent has solved these tasks before this run.

## Subject, Control, and Variants

Reuse the BR-007 archive (Task 3, 4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398). Extract project/{cmd,internal,configs,db,go.mod,go.sum} unchanged. Add a single synthetic report API and its two public anchors to each copy. A sees code and public tests. B adds docs/decisions.json with all records. H adds to B one AGENTS.md line selected deterministically from the archive by exact operation and active status. No model is called for retrieval. H vs A measures information plus delivery. B vs A measures availability. H vs B measures proactive delivery given equal access. This is a lightweight prototype.

## Variables

All arms use the same request, exported types, stub, public checks, clocks and tools per task. Neither the request nor the code identifies the active version. Each task has two complementary business contexts and a distinct expected behavior for the same input under each. The user request permits explicit assumptions when information is missing. Host load, service caching, tool choices, and variant start order may affect elapsed time and tokens.

## Dataset and Traffic Model

Six operations over real Go APM record types cover fleet, alert, batch, binding, release and audit. Two synthetic policy versions per operation, three binary decisions each, two probes per decision, five shared anchor/guard inputs per task version. Each archive has six active decisions, six retired and six draft records. 12 triples, 36 fresh sessions. This bounded design prioritizes six independent task families and a counterfactual per family over repeated identical requests. Each policy version runs once per arm. No production data.

## Environment and Isolation

MacOS 15.7.3 arm64, Go 1.25.4 with existing offline module cache, Python 3.10.4, CLI 0.178.0-alpha.5, gpt-6.3-astra medium. Isolated one-commit projects, private home, workspace-write, cloned warm Go build caches. Six concurrent sessions share the machine, no database or integration services. Measure wall time with a monotonic clock including guide generation, excluding common preparation and independent grading.

## Procedure and Commands

Use a fresh DIR, pinned f.tar.gz and extracted seed as above. Warm DIR/cache with GOPROXY=off go test -count=1 ./... on seed. Run python3 -B protocol/cases.py DIR, then control.py DIR. Require all 12 correct implementations green, each single inverted rule detected alone, and all three failures for opposite implementations. Preflight corrected a Go vet issue in generated control code before scoring. Confirm CLI availability separately. Run python3 -B protocol/run.py DIR CLI. Six waves of two triples rotate arm order, alternating version order by task. No quality-based early stopping or replacement calls. Limit each session to 300 s. After completion, use go test -count=1 ./... on the submission and score production Go alone on a clean copy with original public and private tests using go test -count=1 -json ./internal/report.

## Metrics and Correctness Checks

Count a rule failure once if either diagnostic input fails, out of 36 per arm. Report both versions correct out of 18 decisions, guard failures separately, strict deliveries requiring in-scope changes, test additions, green submitted and independent suites, and model confirmation. Count missing or unbuildable implementations as three misses and failed guards. Verify record exposure from actual model input or command output. Aggregate the final turn usage as sum(input_tokens − cached_input_tokens + output_tokens) per arm, including guide consumption. Also show gross tokens, paired median/min/max, pairwise band counts and elapsed time. No padding, extrapolated completions or exclusion of outliers. The band is an observed aggregate acceptance gate, not a runtime per-token limiter.

## Decision Rule

Require all 12 triples confirmed with usage and valid isolation. Incomplete evidence is inconclusive, runner failure is errored. Compare H vs A on summed misses across both versions of each of six tasks using a two-sided exact sign test on non-ties at 0.05. Pass only with fewer misses, p ≤ 0.05, no increase in guard failures, all H submissions passing submitted tests and H/A total proxy in [0.95,1.05]. Fail for outside band, added guard failures, failing H submitted tests or significant worsening. Otherwise inconclusive. H3, H4 and individual cost deltas are descriptive. No assumption of independent probes or statistical equivalence.

## Evidence Requirements

Protocol checksum list SHA-256 4179c69142824016aaefa66b433d42e89a4d5ac026e41428605091eb212fa2f3. Preserve controls, policy archives, generated prompts or generator, job allocation, baseline trees, model confirmations, guide visibility, CLI usage, duration, command counts, session and patch digests, independent Go results, aggregation and grading scripts. Keep unsanitized logs private.

## Safety, Cleanup, and Recovery

Local disposable directories only. Stop the runner after a wave on lost model access or invalid completion. Clean up temporary credential links even on timeout. Remove build caches after use. Never commit to source repositories, deploy or connect to shared databases.

## Boundaries and Extrapolation

This measures synthetic read-side decisions and explicit operation names over a pinned APM fixture. The counterfactual prevents reliable inference from code alone. Missing decisions are scored against customer-specific expectations, not attributed to poor coding skill. No estimate for implicit intent extraction, full Kit hooks, unseen repositories, production defect prevalence, dollar cost or stable token equivalence.
