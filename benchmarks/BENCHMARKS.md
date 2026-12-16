# Engineering Benchmarks

This file is the repository entry point and rebuildable index for reproducible
Benchmark evidence.

## How to read this index

- A Suite (`B-NNN`) defines a long-lived measurement subject, accountable
  owner, safety boundary, and expected consumers.
- A Scenario (`BS-NNN`) predeclares one reusable protocol and decision rule
  before results are visible.
- A Run (`BR-NNN`) records one execution against immutable subject and harness
  revisions. Its sealed bundle contains the Scenario snapshot, Result,
  artifacts, and Evidence Manifest.
- Existing load-test scripts remain in the normal source tree. A Scenario names
  their executable entrypoint; the Run records the exact harness revision.
- Research may interpret several sealed Runs. An ExecPlan declares Scenario IDs
  as independent completion gates. CI and Runbooks may repeat stable Scenarios.
- The managed tables below are projections. Rebuild them with
  `benchctl reindex`; edit Suite, Scenario, and Result facts instead.

```mermaid
flowchart LR
    B["Suite B-NNN"] --> S["Scenario BS-NNN"]
    S --> R["Run BR-NNN"]
    R --> E["sealed evidence<br/>snapshot + result + artifacts + manifest"]
    E --> C["Research / ExecPlan / CI"]
```

## Suites

| ID | Status | Title | Owner | Scenarios | Runs | Path |
|---|---|---|---|---:|---:|---|
| [B-001](suites/b-001_spec-activation-correctness/BENCHMARK.md) | active | Spec activation correctness baseline | RepoFoundry Maintainer | 1 | 2 | `suites/b-001_spec-activation-correctness/BENCHMARK.md` |
| [B-002](suites/b-002_gpt63-agent-delivery/BENCHMARK.md) | active | GPT-6.3 coding outcomes with repository guidance | RepoFoundry Maintainer | 6 | 6 | `suites/b-002_gpt63-agent-delivery/BENCHMARK.md` |
| [B-003](suites/b-003_gpt63-spec-compliance/BENCHMARK.md) | active | GPT-6.3 Engineering Spec adherence | RepoHarnessKit Maintainer | 5 | 5 | `suites/b-003_gpt63-spec-compliance/BENCHMARK.md` |
| [B-004](suites/b-004_gpt63-project-rules/BENCHMARK.md) | active | GPT-6.3 project constraints on upstream changes | RepoHarnessKit Maintainer | 1 | 1 | `suites/b-004_gpt63-project-rules/BENCHMARK.md` |
| [B-005](suites/b-005_gpt63-skill-usage/BENCHMARK.md) | active | GPT-6.3 Skill guidance cost and review quality | RepoHarnessKit Maintainer | 1 | 1 | `suites/b-005_gpt63-skill-usage/BENCHMARK.md` |

## Scenarios

| ID | Suite | Status | Title | Runs | Path |
|---|---|---|---|---:|---|
| [BS-001](suites/b-001_spec-activation-correctness/scenarios/bs-001_readonly-candidate-baseline.md) | B-001 | active | Read-only candidate retrieval and scope baseline | 2 | `suites/b-001_spec-activation-correctness/scenarios/bs-001_readonly-candidate-baseline.md` |
| [BS-002](suites/b-002_gpt63-agent-delivery/scenarios/bs-002_adaptive-vs-native.md) | B-002 | active | Compare native Codex and adaptive RepoHarnessKit on APM policy tasks | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-002_adaptive-vs-native.md` |
| [BS-003](suites/b-002_gpt63-agent-delivery/scenarios/bs-003_cross-module-contracts.md) | B-002 | active | Hidden business defects across APM policy, rollout and receipt paths | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-003_cross-module-contracts.md` |
| [BS-004](suites/b-002_gpt63-agent-delivery/scenarios/bs-004_lite-public-feedback.md) | B-002 | active | Compare native, full and lightweight workflows with live PostgreSQL feedback | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-004_lite-public-feedback.md` |
| [BS-005](suites/b-002_gpt63-agent-delivery/scenarios/bs-005_metricsql-transfer.md) | B-002 | active | History-blind MetricsQL repair with lexical Go retrieval | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-005_metricsql-transfer.md` |
| [BS-006](suites/b-002_gpt63-agent-delivery/scenarios/bs-006_ast-trace-effectiveness.md) | B-002 | active | Go AST and runtime path retrieval with test effectiveness checks | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-006_ast-trace-effectiveness.md` |
| [BS-007](suites/b-002_gpt63-agent-delivery/scenarios/bs-007_external-decisions.md) | B-002 | active | Business decisions absent from code under a five percent token band | 1 | `suites/b-002_gpt63-agent-delivery/scenarios/bs-007_external-decisions.md` |
| [BS-008](suites/b-003_gpt63-spec-compliance/scenarios/bs-008_spec-obligations.md) | B-003 | active | Matched rule checks on Go changes and derived engineering documents | 1 | `suites/b-003_gpt63-spec-compliance/scenarios/bs-008_spec-obligations.md` |
| [BS-009](suites/b-003_gpt63-spec-compliance/scenarios/bs-009_focused-obligations.md) | B-003 | active | Target only high-yield obligations within the native token band | 1 | `suites/b-003_gpt63-spec-compliance/scenarios/bs-009_focused-obligations.md` |
| [BS-010](suites/b-003_gpt63-spec-compliance/scenarios/bs-010_router-end-to-end.md) | B-003 | active | Native vs installed adaptive Router before and after focused reminders | 1 | `suites/b-003_gpt63-spec-compliance/scenarios/bs-010_router-end-to-end.md` |
| [BS-011](suites/b-003_gpt63-spec-compliance/scenarios/bs-011_compact-router.md) | B-003 | active | Batched candidate review with exact delivery and short receipts | 1 | `suites/b-003_gpt63-spec-compliance/scenarios/bs-011_compact-router.md` |
| [BS-012](suites/b-003_gpt63-spec-compliance/scenarios/bs-012_lite-entry.md) | B-003 | active | Standalone Codex guidance against native GPT-6.3 | 1 | `suites/b-003_gpt63-spec-compliance/scenarios/bs-012_lite-entry.md` |
| [BS-013](suites/b-004_gpt63-project-rules/scenarios/bs-013_dskit-transfer.md) | B-004 | active | Native, Lite and project rules with and without executable examples on dskit | 1 | `suites/b-004_gpt63-project-rules/scenarios/bs-013_dskit-transfer.md` |
| [BS-014](suites/b-005_gpt63-skill-usage/scenarios/bs-014_skill-review.md) | B-005 | active | Review decisions under full and compact Skill guidance | 1 | `suites/b-005_gpt63-skill-usage/scenarios/bs-014_skill-review.md` |

## Runs

| ID | Scenario | Status | Outcome | Subject revision | Supersedes | Path |
|---|---|---|---|---|---|---|
| [BR-001](suites/b-001_spec-activation-correctness/runs/br-001_readonly-main-4c569127/RESULT.md) | BS-001 | sealed | errored | git:4c56912785f498232c69722bd6327b92aaed4a04 | — | `suites/b-001_spec-activation-correctness/runs/br-001_readonly-main-4c569127/RESULT.md` |
| [BR-002](suites/b-001_spec-activation-correctness/runs/br-002_readonly-main-complete/RESULT.md) | BS-001 | sealed | inconclusive | git:4c56912785f498232c69722bd6327b92aaed4a04 | BR-001 | `suites/b-001_spec-activation-correctness/runs/br-002_readonly-main-complete/RESULT.md` |
| [BR-005](suites/b-002_gpt63-agent-delivery/runs/br-005_gpt63-adaptive-pairs/RESULT.md) | BS-002 | sealed | inconclusive | sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398 | — | `suites/b-002_gpt63-agent-delivery/runs/br-005_gpt63-adaptive-pairs/RESULT.md` |
| [BR-006](suites/b-002_gpt63-agent-delivery/runs/br-006_gpt63-cross-module/RESULT.md) | BS-003 | sealed | inconclusive | sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398 | — | `suites/b-002_gpt63-agent-delivery/runs/br-006_gpt63-cross-module/RESULT.md` |
| [BR-007](suites/b-002_gpt63-agent-delivery/runs/br-007_gpt63-lite-triples/RESULT.md) | BS-004 | sealed | inconclusive | sha256:4681634fe89b8ba56e46e73d943ded022f86666b476f9209eb847ca203414398 | — | `suites/b-002_gpt63-agent-delivery/runs/br-007_gpt63-lite-triples/RESULT.md` |
| [BR-008](suites/b-002_gpt63-agent-delivery/runs/br-008_gpt63-metricsql-blind/RESULT.md) | BS-005 | sealed | inconclusive | sha256:546edef3d2511bd69cd4f8f604cfabd1bc2cef37e2c6443712217822bd2ea179 | — | `suites/b-002_gpt63-agent-delivery/runs/br-008_gpt63-metricsql-blind/RESULT.md` |
| [BR-009](suites/b-002_gpt63-agent-delivery/runs/br-009_gpt63-ast-effect/RESULT.md) | BS-006 | sealed | inconclusive | sha256:546edef3d2511bd69cd4f8f604cfabd1bc2cef37e2c6443712217822bd2ea179 | — | `suites/b-002_gpt63-agent-delivery/runs/br-009_gpt63-ast-effect/RESULT.md` |
| [BR-010](suites/b-002_gpt63-agent-delivery/runs/br-010_gpt63-external-decisions/RESULT.md) | BS-007 | sealed | failed | sha256:f16c8ea74be862575fc11f0758d80eb5b3c6d3cab087741c7ec0f6553726fa24 | — | `suites/b-002_gpt63-agent-delivery/runs/br-010_gpt63-external-decisions/RESULT.md` |
| [BR-011](suites/b-003_gpt63-spec-compliance/runs/br-011_gpt63-spec-adherence/RESULT.md) | BS-008 | sealed | failed | sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08 | — | `suites/b-003_gpt63-spec-compliance/runs/br-011_gpt63-spec-adherence/RESULT.md` |
| [BR-012](suites/b-003_gpt63-spec-compliance/runs/br-012_gpt63-focused-adherence/RESULT.md) | BS-009 | sealed | passed | sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08 | — | `suites/b-003_gpt63-spec-compliance/runs/br-012_gpt63-focused-adherence/RESULT.md` |
| [BR-013](suites/b-003_gpt63-spec-compliance/runs/br-013_router-end-to-end/RESULT.md) | BS-010 | sealed | failed | sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08 | — | `suites/b-003_gpt63-spec-compliance/runs/br-013_router-end-to-end/RESULT.md` |
| [BR-014](suites/b-003_gpt63-spec-compliance/runs/br-014_compact-router/RESULT.md) | BS-011 | sealed | passed | sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08 | — | `suites/b-003_gpt63-spec-compliance/runs/br-014_compact-router/RESULT.md` |
| [BR-015](suites/b-003_gpt63-spec-compliance/runs/br-015_lite-entry/RESULT.md) | BS-012 | sealed | failed | sha256:deda8e6fa634f81684ec856a998c6409d388bd1dea36a7b88a45c62df12b0e08 | — | `suites/b-003_gpt63-spec-compliance/runs/br-015_lite-entry/RESULT.md` |
| [BR-016](suites/b-004_gpt63-project-rules/runs/br-016_dskit-transfer/RESULT.md) | BS-013 | sealed | failed | sha256:e3f812726b71cf163e93bcf96493c29c3da4a016f1ad5488b902d7fd2ab7d9aa | — | `suites/b-004_gpt63-project-rules/runs/br-016_dskit-transfer/RESULT.md` |
| [BR-017](suites/b-005_gpt63-skill-usage/runs/br-017_skill-review/RESULT.md) | BS-014 | sealed | passed | sha256:d232205806603fffc30ee447e93bfa58c79220d80e0c94626e511472fd0abea5 | — | `suites/b-005_gpt63-skill-usage/runs/br-017_skill-review/RESULT.md` |
