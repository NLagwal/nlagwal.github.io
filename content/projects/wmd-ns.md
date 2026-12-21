+++
title = "WMD-NS"
description = "An autonomous overnight software maintenance runner with policy enforcement, verification, and crash recovery."
technologies = ["TypeScript", "Node.js", "Omega Core", "SonarQube Cloud", "Tirion"]
repository = "https://github.com/NLagwal/WMD-NS"
weight = 20
toc = true
+++

WMD-NS was built for the WeMakeDevs Night Shift hackathon.

The idea was to have an agent work through a repository's maintenance
backlog overnight, without having to constantly supervise it.

The problem with that is fairly obvious: what happens when the agent
makes a bad change, gets stuck, or the machine running it dies?

Most of the interesting work in this project revolves around those
questions, rather than the code generation itself.

## How it works

The system fetches actual issues from SonarQube Cloud and uses an
agentic workflow to triage, plan, implement, and verify changes.

I divided the workflow into five stages:

- Backlog triage
- Policy and patch planning
- Remediation
- Verification
- Morning reporting

Omega Core handles the workflow orchestration, while a headless
Tirion worker performs the actual code modifications.

The agent doesn't get to arbitrarily decide what needs fixing.
Every change must originate from a real issue in the backlog.

## Putting boundaries around the agent

I didn't want the agent to have unrestricted access to the repository.

The policy engine enforces several constraints:

- A maximum of five modified files per patch.
- A maximum of 200 diff lines per patch.
- Restrictions on sensitive files and directories.
- Draft pull requests rather than direct merges.

Changes are checked against the policy both before and after execution.

The worker also receives a restricted environment instead of inheriting
all of the parent's credentials and environment variables.

## Verification

An LLM saying that its own patch is correct isn't particularly convincing.

The runner uses deterministic checks, including tests and patch-policy
validation, to decide whether a proposed change should be accepted.

Failed changes can be reverted and quarantined rather than allowing
the runner to continue building on a broken state.

## Crash recovery

Since the system is intended to run unattended for several hours,
failure recovery was something I wanted to treat as a first-class
part of the architecture.

Progress is saved through atomic checkpoints. If the process dies,
the runner can resume without repeating completed work or resetting
the original shift deadline.

This also makes the execution history easier to inspect afterward.

## A real run

I used the runner against my fork of yargs.

The first shift produced a draft pull request:

[View Shift #1 — yargs](https://github.com/NLagwal/yargs/pull/1)

The repository contains run artifacts, tests, and documentation for
the maintenance workflow.

## Limitations

This is still an experimental autonomous maintenance system.

Passing tests and satisfying a patch policy don't necessarily mean
that a change is correct. Human review remains necessary before
merging generated patches.

For me, the interesting part of this project was exploring how to
build an agentic system around the assumption that both the agent
and the infrastructure running it can fail.
