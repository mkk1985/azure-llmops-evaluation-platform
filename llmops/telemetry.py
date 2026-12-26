"""Safe dimensions for observability exporters. No prompts, source text or identifiers."""
def metric_events(report):
    yield {"name":"llm.eval.pass_rate","value":report["pass_rate"],"attributes":{"environment":"offline"}}
    yield {"name":"llm.eval.latency.p95_ms","value":report["p95_latency_ms"],"attributes":{"environment":"offline"}}
    yield {"name":"llm.eval.cost.mean_estimate","value":report["mean_estimated_cost"],"attributes":{"currency":"USD","environment":"offline","estimate":True}}
    yield {"name":"llm.eval.release_gate","value":int(report["release"]),"attributes":{"environment":"offline"}}
