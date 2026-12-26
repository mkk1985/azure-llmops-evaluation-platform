# LLMOps evaluation architecture

```mermaid
flowchart LR
 D[Versioned synthetic dataset] --> E[Deterministic evaluator]
 C[Candidate response + usage] --> E
 B[Versioned reference baseline] --> E
 E --> G{Release gates}
 G -->|Pass| A[Release approval]
 G -->|Fail| X[Block release / regression triage]
 E --> T[Redacted metrics]
 T -.-> O[Azure Monitor / Application Insights]
```

Version input datasets, prompts, model deployment, evaluation logic and reference baseline together. The evaluator enforces exact case coverage, safe output, citation allowlists, expected abstention, term checks, p95 latency and mean estimated cost. Negative-control mutations prove the gate detects failures, not just the happy path.

## Production design decisions

- Capture runs through **Microsoft Foundry** and validated model adapters; use representative test slices, calibrated human labels, safety/adversarial evaluations and holdout datasets.
- Map the redacted metric events to OpenTelemetry metrics and Azure Monitor. Record provider/model version, prompt version and release environment as low-cardinality dimensions; do not record prompts, secrets or unrestricted identifiers.
- Derive tariffs from the actual deployment contract; estimates in fixtures are fictional. Measure network end-to-end latency with a consistent clock.
- Use a gated promotion workflow with accountable review, rollback trigger, canaries and periodic drift evaluation.
- Require additional safety and quality evidence before live release. Deterministic matching is not semantic groundedness or a compliance guarantee.

References: [Microsoft Foundry evaluation](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-evaluators), [Azure Monitor OpenTelemetry](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-enable).
