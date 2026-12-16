---
schema_version: "1.1"
metadata_schema: "1"
artifact_type: benchmark-scenario
id: "BS-002"
suite_id: "B-002"
title: "Compare native Codex and adaptive RepoHarnessKit on APM policy tasks"
status: "active"
author: "Codex"
owner: "RepoFoundry Maintainer"
created: "2026-12-16"
updated: "2026-12-16"
---

# Compare native Codex and adaptive RepoHarnessKit on APM policy tasks

## Question and Hypothesis

Does the adaptive bundle raise complete deliveries within five minutes per session? H1 predicts more fully accepted attempts in B than A. A tie or reversal refutes the sample prediction. H2 predicts higher median paired elapsed time and uncached input plus output in B. A nonpositive difference refutes that component. Earlier Router replays, runtime and hook probes did not run the scored tasks. The build probe blocked go test before activation.

## Subject, Control, and Variants

Use the SHA-256 pinned Task 3 archive identified in evals/spec-activation/corpus.json. Run the official upgrade to candidate 0.15.5 at 86a3d23 with adaptive governance. A strips active workflow entrypoints, specs, workflow-only README tail and validation job as listed in run.py. B retains the full upgraded project including reviewed native hooks. Preserve shared Go code, business documentation and CI. Compare the combined treatment only.

## Variables

Hold task, model gpt-6.3-astra, medium reasoning, workspace-write permissions, local offline dependencies and clock limit fixed. Change only repository guidance. Shared machine load, hosted inference, cache reuse and tool timing may vary. No user coaching or reruns.

## Dataset and Traffic Model

Use the three prompts and shared suffix in tasks.json and run.py. Fix SERVICE matching, prevent invalid UTF-8 identity collisions and add sampling contract tests. Two rounds per condition give six pairs, twelve sessions total. These are bounded Go maintenance tasks in one real snapshot. No production data.

## Environment and Isolation

Darwin arm64, Go 1.25.4, Python 3.10, Codex CLI 0.178.0-alpha.5. Fresh home, Git repository, runtime and cloned warm Go cache per trial. The coordinator supplies its existing ChatGPT login by a temporary link and removes the link on exit. Hidden tests and other runs stay outside project roots. Check logs for contamination. This is logical separation on one host, not VM isolation.

## Procedure and Commands

Extract the pinned fixture under private DIR/init/project using baseline.extract_fixture. Preview then apply scripts/foundryctl.py --repo DIR/init/project upgrade --to 0.15.5. Compare hook files against the reviewed checkout before enabling them. Warm DIR/cache using GOCACHE and offline go test ./internal/policy ./internal/config. Confirm original tests pass, both holdouts fail on seed and every mutation has one target. Run python3 -B protocol/run.py DIR CLI with archive DIR/f.tar.gz. Launch four sessions per wave in service, utf8, sampling order, reverse task and arm order in round two. Two repetitions probe variability within an interactive budget. No warmup model attempt on scored tasks. CLI wall clock includes startup, routing and checks.

## Metrics and Correctness Checks

Primary outcome per session requires a completed turn, only internal/policy Go changes, clean gofmt on edits and green go test -count=1 ./internal/policy. For fixes, retest implementation with pristine tests plus hidden Go cases and require the submitted tests to fail with a test assertion against the original implementation. For sampling only test files may change and all twelve independent mutations in mutants.py must trigger test failures. Never count compilation failures as detections. Also report behavior and test coverage separately, elapsed seconds and token usage (input minus cached plus output, no monetary inference). Summarize paired differences by median and range. Use the exact two-sided sign test on discordant primary outcomes, exploratory given repeated tasks.

## Decision Rule

Include all attempts and count timeouts at 300 s as incomplete. No retry or early stopping for outcomes. Require six pairs with verified model records and native B hook startup. Runtime or contamination gaps preclude a decisive verdict. For H1 pass on positive difference and exact p < 0.05, fail on negative difference and p < 0.05, otherwise inconclusive. Secondary observations cannot override H1. Exclude incomplete usage from token pairs only.

## Evidence Requirements

Freeze the file hashes in checksums, whose SHA-256 is 0d27030f60b71893ac2e41171aa808e9b8b207affb47915f880e15680868ca82. Retain portable per-session observations, model usage, status, grading logs and protocol. Keep full JSONL, patches, machine identifiers and stderr private on host. No grading by provisional Spec labels.

## Safety, Cleanup, and Recovery

Stop for unsafe tool requests, quota exhaustion or broken isolation. Use only disposable local repositories. Do not modify upstream or personal configuration. Remove temporary auth links, keep evidence separate, discard transient caches after grading. New runs for corrections.

## Boundaries and Extrapolation

Limited to this project, model settings and budget. No production or long-task claim. A passing functional check alone says nothing about Spec compliance. Small sample tests are descriptive even when all observed outcomes agree.
