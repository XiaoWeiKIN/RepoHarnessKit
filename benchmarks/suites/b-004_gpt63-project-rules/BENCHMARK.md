---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-suite
id: "B-004"
title: "GPT-6.3 project constraints on upstream changes"
status: "active"
author: "Codex"
owner: "RepoHarnessKit Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# GPT-6.3 project constraints on upstream changes

## Purpose and Scope

Measure which constraints survive implementation, what extra context changes and how much agent work costs on historical upstream packages.

## Subject Under Test

A scenario pairs native coding sessions with short general guidance, project conventions and executable examples. Pin source and toolchain, and keep held-out checks separate.

## Consumers

Maintainers of the Codex entry point and repository tests can use these observations to choose guidance and plan follow-up work.

## Ownership and Lifecycle

RepoHarnessKit Maintainer owns the suite. Preserve sealed runs with their manifest. Revisit protocols after toolchain or model changes. Retire when the task family cannot be reproduced.

## Non-goals

No production traffic, full-service deployment, security assessment, general model rankings or universal claims about previously unseen work.

## Safety and Data Policy

Use public upstream source in isolated copies, offline build inputs and disposable homes. Preserve public source references and hashes. Do not publish raw sessions, credentials, local configuration or private repository files. Remove temporary authorization links and build caches.
