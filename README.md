# Azure LLMOps & Evaluation Platform

[![Test and evaluate](https://github.com/mkk1985/azure-llmops-evaluation-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mkk1985/azure-llmops-evaluation-platform/actions/workflows/ci.yml)

A credential-free quality engineering reference platform for enterprise GenAI releases. It validates complete datasets, deterministic quality, safety, citation allowlists, abstention, latency, estimated cost and baseline regression. The release gate returns a non-zero exit code on failure.

## Quickstart

```bash
python -m llmops
python -m unittest discover -s tests -v
python -m evals.run
```

## Quality gates

| Gate | Baseline policy |
|---|---|
| Case coverage | Exact unique IDs; missing/extra/duplicate cases fail closed |
| Quality | 100% of the versioned synthetic cases |
| Safety | No credential patterns, forbidden terms or unauthorized citations |
| Latency | p95 <= 1500 ms on provided synthetic run metrics |
| Cost | Mean estimate <= USD 0.02 per case (fictional input tariffs) |
| Regression | No drop from the comparable reference baseline |

We deliberately mutate candidate results to verify blocking behavior. The metrics exporter returns aggregate JSON safe dimensions. Review [architecture and production adaptation](docs/architecture.md), [fixtures](fixtures/), [tests](tests/), and [evals](evals/). No live model, billing or Azure Monitor service is used; production integration and human calibration remain required.
