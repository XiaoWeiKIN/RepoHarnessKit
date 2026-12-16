---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-suite
id: "B-002"
title: "GPT-6.3 coding outcomes with repository guidance"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# GPT-6.3 coding outcomes with repository guidance

## Purpose and Scope

Measure first-attempt task delivery, regression detection, elapsed time and token use under the same model.

## Subject Under Test

Fresh Codex sessions run in disposable Git copies of a pinned Go APM fixture. Scenarios identify the exact workflow and model.

## Consumers

RepoHarnessKit maintainers can use these measurements to prioritize workflow changes.

## Ownership and Lifecycle

RepoFoundry Maintainer retains sealed evidence and creates a fresh scenario for material changes. Retire when the fixture can no longer run.

## Non-goals

No production traffic, cost forecast, formal Spec compliance or model ranking.

## Safety and Data Policy

Use isolated home directories and synthetic inputs. Keep authentication, full model traces and unfiltered output outside the bundle. Seal portable observations and hashes.
