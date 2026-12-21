+++
title = "ORION"
description = "Machine-learning action router for structured training decisions."
technologies = ["Python", "scikit-learn", "FastAPI"]
weight = 10
toc = true
+++

Orion explores the use of machine learning for structured,
context-aware decision-making in physical training.

## Architecture

The system uses a dedicated classification model to select actions,
rather than delegating the entire decision to a language model.

## Evaluation

| Metric | Result |
|--------|--------|
| Training samples | 2230 |
| Evaluation samples | 235 |
| Input features | 20 |
| Cross-validation accuracy | 89.60% |
| Evaluation accuracy | 88.51% |
| LLM baseline accuracy | 68.51% |

## Implementation

The action router is implemented using Python, scikit-learn
and FastAPI.
