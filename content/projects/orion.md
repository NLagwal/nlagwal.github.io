+++
title = "Orion"
description = "A fine-tuned language model and ML-based action router for adaptive endurance coaching."
technologies = ["Python", "PyTorch", "QLoRA", "scikit-learn", "llama.cpp", "FastAPI"]
repository = "https://github.com/NLagwal/Orion"
weight = 10
toc = true
+++

Orion started as an experiment in using AI for endurance coaching.

The idea was fairly simple: take an athlete's daily training data,
understand their current condition, and decide how their training
should be adjusted.

But instead of trying to make an LLM do everything, I wanted to see
whether separating decision-making from language generation would
actually work better.

Turns out, it did.

## How it works

I ended up splitting the system into three parts:

- A fine-tuned Qwen 2.5 3B language model.
- A gradient-boosting classifier for action selection.
- A deterministic guardrail layer for safety-related conditions.

The classifier decides what action to take, while the LLM handles
the explanation and structures the response.

The model takes into account resting heart rate, sleep, heart rate
variability, training load, subjective feedback, and other athlete
telemetry.

## Training the model

I fine-tuned Qwen 2.5 3B using QLoRA through Unsloth.

I wanted to keep the model small enough to run locally, so I eventually
exported the merged checkpoint to Q8_0 GGUF and ran inference using
llama.cpp.

| Parameter | Value |
|---|---:|
| Training examples | 2,230 |
| Evaluation examples | 235 |
| Router input features | 20 |
| Training epochs | 2 |
| LoRA rank | 32 |
| LoRA alpha | 64 |
| Quantization | Q8_0 |

The action router was implemented using scikit-learn and exposed
through a local FastAPI service.

## Did it actually work?

This was probably the most interesting part of the project.

I evaluated three different approaches on the same held-out dataset:
the LLM on its own, the classifier on its own, and a combination of
the two.

| Approach | Action accuracy |
|---|---:|
| LLM only | 68.51% |
| Gradient-boosting classifier | 88.51% |
| Hybrid system | 88.51% |

The classifier outperformed the fine-tuned LLM by 20 percentage points.

The hybrid system matched the classifier's accuracy while maintaining
100% schema validity. The guardrails did not trigger on this particular
evaluation split, so they aren't responsible for the improvement.

What I found particularly interesting was that the more complex model
wasn't necessarily the better decision-maker. Giving each component
a narrower responsibility turned out to be a better approach.

## Running it locally

I benchmarked inference on my RTX 4070 Laptop GPU using llama.cpp
with the Q8_0 GGUF checkpoint.

| Metric | Result |
|---|---:|
| Median latency | 2.79 s |
| 95th percentile latency | 3.10 s |
| Generation throughput | 59.3 tokens/s |

## Limitations

There's still a fair bit of work to be done.

The labels are synthetic, a significant portion of the dataset has
missing telemetry, and some action classes are underrepresented.

The system also missed three escalation cases during evaluation,
so the overall accuracy shouldn't be interpreted as a guarantee
of safety or reliability.

For now, Orion is an experiment in model specialization and structured
decision-making, rather than a production-ready coaching system.

The training configurations, evaluation scripts, and benchmark results
are available in the repository.
