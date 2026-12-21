+++
title = "Spektr"
description = "A lightweight eBPF telemetry probe for Gentoo Linux, written in Rust."
technologies = ["Rust", "eBPF", "Aya", "Linux", "Gentoo"]
weight = 40
toc = true
+++

Spektr is an experiment in building a small, single-binary telemetry
probe for Linux using eBPF and Rust.

I wanted something that could observe what was happening on my
system without bringing along an entire monitoring platform.

Most existing tools in this space are considerably more comprehensive
than what I need for this particular use case.

The idea with Spektr is to keep the probe itself small, collect
structured events, and leave the interpretation of those events
to whatever consumes them.

## Architecture

The project is divided into three main Rust components:

- `spektr-ebpf`: the kernel-side eBPF programs.
- `spektr-common`: event definitions shared between kernel and
  userspace.
- `spektr`: the userspace agent responsible for loading probes
  and consuming events.

I'm using Aya so that both the eBPF programs and the userspace
agent can be written in Rust.

Events are transferred from kernel space through a ring buffer.
The userspace agent then converts them into JSONL for further
processing.

## Current implementation

The execution sensor is working.

It attaches to the `syscalls/sys_enter_execve` tracepoint and
collects information about processes that attempt to execute
a program.

The events currently carry:

- Process ID.
- User and group IDs.
- Pre-execution process name.
- Executable path.
- Wall-clock timestamp.

The userspace agent reads the ring buffer and streams the
resulting events to stdout.

One interesting part of the implementation was dealing with the
tracepoint layout itself. Rather than blindly assuming a fixed
layout, the agent checks BTF availability and verifies the relevant
tracepoint format against the running kernel at startup.

## Why Gentoo?

Gentoo is my daily driver, and I wanted to build something that
fits naturally into the way I manage my system.

The eventual goal is to make installation as straightforward as:

    emerge spektr

That includes providing useful errors when kernel features such
as BTF are unavailable, rather than leaving the user to work out
why a probe refuses to load.

## What's next?

The execution sensor is only the first part of the project.

| Feature | Status |
|---|---|
| Execution telemetry | Implemented |
| JSONL event streaming | Implemented |
| Kernel compatibility preflight | Implemented |
| File-open telemetry | Planned |
| Network-connect telemetry | Planned |
| Argument and parent-process tracking | Planned |
| Unix socket output | Planned |
| Gentoo ebuild | Planned |

I'm also experimenting with consuming the telemetry through an
analysis layer, but the probe itself is intended to remain
independent of whatever performs that analysis.

## Scope and limitations

Spektr is a telemetry probe, not an enforcement mechanism.

I don't have committed performance benchmarks or detection
validation results for it yet, so I'm deliberately avoiding
claims about its overhead or effectiveness.

For now, the objective is to get the fundamentals right:
reliable event collection, a well-defined event schema,
and clean communication between kernel space and userspace.
