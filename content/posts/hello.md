+++
title = "Engineering at the Edge: Systems, Intelligence and Open Source"
date = 2026-12-21
draft = false
toc = true
description = "An exploration of systems engineering, artificial intelligence, and open-source development."
tags = ["linux", "systems", "ai", "engineering"]
categories = ["Technology"]
+++


{{< figure
    src="/images/pr-33319.png"
    caption="My upstream contribution to llama.cpp — PR #33319"
    alt="Screenshot of my llama.cpp pull request implementing negative string indexing"
>}}

Software engineering is not merely about making things work. It is about understanding why they work, identifying where they fail, and designing systems that remain reliable under imperfect conditions.

I am Nakul Lagwal, a computer science undergraduate interested in systems programming, artificial intelligence, Linux infrastructure, and open-source software.

My approach to engineering is relatively straightforward: understand the fundamentals, measure what matters, eliminate unnecessary complexity, and build things that solve real problems.

> Complexity is not evidence of sophistication. Sometimes the most elegant solution is the one that removes the most code.

---

## 01. Technical interests

My primary interests lie at the intersection of low-level computing and intelligent systems.

- Systems programming
  - Memory management
  - Operating system internals
  - Linux kernel development
  - eBPF instrumentation
- Artificial intelligence
  - Large language models
  - Inference optimization
  - Agentic architectures
  - Retrieval-augmented generation
- Infrastructure
  - Virtualization
  - Containerization
  - Networking
  - Automated deployments

## 02. Development environment

My primary workstation runs Gentoo Linux.

| Component | Specification |
|-----------|---------------|
| CPU | Intel Core i9-14900HX |
| GPU | NVIDIA RTX 4070 Laptop |
| VRAM | 8 GB |
| Operating system | Gentoo Linux |
| Display server | Wayland |
| Shell | Zsh |
| Editor | Neovim |
| Terminal | Alacritty |

I prefer environments that give me direct control over the software stack. Gentoo provides an opportunity to understand dependencies, compiler behavior, kernel configuration, and the relationship between software and hardware.

### System information

```bash
$ uname -a
Linux hroza x86_64 GNU/Linux

$ echo $SHELL
/bin/zsh

$ nvidia-smi
NVIDIA GeForce RTX 4070 Laptop GPU
```

---

## 03. Selected projects

### ORION — Intelligent Action Router

Orion is a machine-learning system designed to translate physiological and training metrics into actionable recommendations.

Rather than relying entirely on a language model to make decisions, Orion uses a dedicated classifier for structured action selection.

| Metric | Result |
|--------|--------|
| Training samples | 2,230 |
| Evaluation samples | 235 |
| Input features | 20 |
| Cross-validation accuracy | 89.60% |
| Evaluation accuracy | 88.51% |
| LLM baseline accuracy | 68.51% |

The classifier is implemented using Python and scikit-learn.

```python
from sklearn.ensemble import HistGradientBoostingClassifier

model = HistGradientBoostingClassifier(
    class_weight="balanced",
    learning_rate=0.05,
    max_iter=500,
    random_state=0,
)

model.fit(X_train, y_train)

predictions = model.predict(X_eval)
```

#### Supported actions

1. Maintain the existing training plan.
2. Substitute low-intensity cardiovascular exercise.
3. Recommend a recovery day.
4. Modify training intervals.
5. Escalate the decision to a human.

The main architectural principle is separation of responsibilities. Language models provide explanations, while deterministic or statistical components handle constrained decisions.

### SPEKTR — Linux Observability

Spektr explores the use of Rust and eBPF for low-level system instrumentation.

Modern operating systems contain enormous amounts of information that conventional monitoring tools do not necessarily expose directly. eBPF provides a programmable interface for observing kernel behavior without requiring traditional kernel modules for every instrumentation task.

A simplified Rust example:

```rust
use std::time::Instant;

fn main() {
    let start = Instant::now();

    for i in 0..1_000_000 {
        std::hint::black_box(i * 2);
    }

    println!("Elapsed: {:?}", start.elapsed());
}
```

### PALADIN — Agentic Security Analysis

Paladin investigates multi-stage agent architectures for authorized security assessment.

The system separates responsibilities into four distinct components:

| Agent | Responsibility |
|-------|----------------|
| Planner | Formulates assessment strategy |
| Executor | Performs authorized operations |
| Critic | Evaluates intermediate results |
| Presenter | Produces structured reports |

The architecture emphasizes controllability and verification rather than an unrestricted autonomous agent.

### APOLLO — Physiological Data Analysis

Apollo explores the integration of wearable-device data with intelligent coaching systems.

Its objective is to provide context-aware training insights using historical activity data, recovery metrics, and structured reasoning.

---

## 04. Open-source development

Open-source software is one of the most effective environments for learning how production software is maintained.

Unlike an isolated personal project, an upstream contribution must account for existing architectural decisions, compatibility requirements, testing infrastructure, and maintainer expectations.

### llama.cpp

Contribution involving negative indexing of strings within the Jinja template implementation.

A simplified C++ demonstration:

```cpp
#include <iostream>
#include <string>
#include <stdexcept>

char index_string(const std::string& value, int index) {
    const int size = static_cast<int>(value.size());

    if (index < 0) {
        index += size;
    }

    if (index < 0 || index >= size) {
        throw std::out_of_range("Invalid string index");
    }

    return value[index];
}

int main() {
    std::string value = "hello";

    std::cout << index_string(value, -1) << '\n';
    std::cout << index_string(value, -2) << '\n';
}
```

Relevant contribution:

- [llama.cpp PR #33319](https://github.com/ggml-org/llama.cpp/pull/33319)

### Uproot

Contribution related to Zstandard compression configuration in the scientific Python ecosystem.

- [Uproot PR #1858](https://github.com/scikit-hep/uproot5/pull/1858)

### Other contributions

- btop
- Gentoo-compatible shell tooling
- Neovim plugins

---

## 05. Engineering principles

### Understand before abstracting

Abstractions are necessary, but they should not become substitutes for understanding.

A programmer working with networking should understand the distinction between TCP and UDP. A machine-learning engineer should understand the relationship between training loss and generalization. A systems programmer should understand the cost of memory allocation and synchronization.

### Measure before optimizing

Optimization without measurement is speculation.

Consider the following illustrative benchmark:

| Implementation | Latency | Memory |
|----------------|--------:|-------:|
| Python baseline | 420 ms | 128 MB |
| Optimized Python | 210 ms | 96 MB |
| C++ implementation | 38 ms | 24 MB |
| Rust implementation | 35 ms | 22 MB |

*These figures are demonstration data, not measured project results.*

Meaningful optimization requires:

- A reproducible baseline.
- Representative workloads.
- Consistent hardware.
- Appropriate measurement tools.
- Validation of correctness.

### Prefer simplicity

Every additional dependency introduces maintenance obligations.

Every additional abstraction introduces cognitive overhead.

Every additional service introduces another possible failure mode.

This does not mean that dependencies, abstractions, or distributed systems are inherently undesirable. It means that their costs must be justified by the problems they solve.

> Make things as simple as the requirements permit, but no simpler.

---

## 06. Notes on language models

Large language models are exceptionally useful interfaces to unstructured information. However, their flexibility is also a source of uncertainty.

A production system should not assume that a model will always produce valid output.

Consider a structured response:

```json
{
    "action": "MAINTAIN_PLAN",
    "confidence": 0.94,
    "reasoning": "Input metrics fall within expected ranges.",
    "requires_review": false
}
```

A corresponding API interface might look like this:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Decision(BaseModel):
    action: str
    confidence: float
    requires_review: bool

@app.get("/decision", response_model=Decision)
def get_decision():
    return Decision(
        action="MAINTAIN_PLAN",
        confidence=0.94,
        requires_review=False
    )
```

The objective is not to eliminate language models from software architectures, but to place them where their capabilities are useful and their limitations are manageable.

---

## 07. Reading and experimentation

Current areas of investigation:

- [x] Linux virtualization and GPU passthrough
- [x] Upstream open-source contributions
- [x] Machine-learning classifiers
- [ ] Advanced LLM inference optimization
- [ ] Distributed GPU infrastructure
- [ ] Kernel-level performance analysis
- [ ] Compiler optimization techniques

### Resources

- [Linux Kernel Documentation](https://docs.kernel.org/)
- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [Hugo Documentation](https://gohugo.io/documentation/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)

---

## 08. Typography test

The following section exists to test rendering across different fonts, languages, and typographic styles.

**Bold text**, *italic text*, ***bold italic text***, ~~strikethrough~~, and `inline code`.

English: The pursuit of knowledge is a continuous process.

Deutsch: Wissen ist Macht.

Русский: Дорогу осилит идущий.

日本語: 継続は力なり。

Mathematical symbols:

α β γ δ ε λ μ π σ Ω

→ ← ↑ ↓ ↔ ∞ ≈ ≠ ≤ ≥

Terminal characters:

```text
╭──────────────────────────────╮
│ SYSTEM STATUS                │
├──────────────────────────────┤
│ CPU         [██████░░]  75%  │
│ MEMORY      [████░░░░]  50%  │
│ GPU         [███████░]  88%  │
│ NETWORK     [██░░░░░░]  25%  │
╰──────────────────────────────╯
```

### Nested headings

#### Level four heading

##### Level five heading

###### Level six heading

### Long code block

```bash
#!/usr/bin/env bash

set -euo pipefail

PROJECT_DIR="$(pwd)"
BUILD_DIR="${PROJECT_DIR}/public"

echo "[INFO] Starting deployment..."

if ! command -v hugo &> /dev/null; then
    echo "[ERROR] Hugo is not installed."
    exit 1
fi

hugo --gc --minify

echo "[INFO] Build directory: ${BUILD_DIR}"
echo "[INFO] Deployment preparation complete."
```

---

## Contact

I am interested in opportunities involving systems engineering, AI infrastructure, machine learning, and open-source development.

- [GitHub](https://github.com/NLagwal)
- [All projects](/projects/)
- [Technical articles](/posts/)

---

*Built with Hugo. Served as static HTML. No unnecessary complexity.*
