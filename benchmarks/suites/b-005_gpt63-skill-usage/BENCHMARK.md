---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-suite
id: "B-005"
title: "GPT-6.3 Skill guidance cost and review quality"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# GPT-6.3 Skill guidance cost and review quality

## Purpose and Scope

Measure agent behavior and resource use across Kit workflows to support entrypoint and reference design.

## Subject Under Test

Each scenario pins Skill text, reference corpus, CLI and work samples. Vary instructions separately from access to deterministic checks.

## Consumers

Maintainers of the root Kit and independently distributed Skills can use the evidence when deciding which guidance must remain on the default path.

## Ownership and Lifecycle

RepoHarnessKit Maintainer owns this series. Retain sealed evidence. Retire scenarios when old fixtures stop being reproducible.

## Non-goals

No deployment, production decisions, model ranking, audit certification or extrapolation to unseen authoring tasks.

## Safety and Data Policy

Synthetic local fixtures and isolated CLI homes only. Never alter real approvals, share secrets, include raw sessions in the bundle or operate external systems. Preserve sanitized observations and remove temporary authorization links.
