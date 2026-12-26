"""Evaluate a positive baseline and intentionally mutated negative controls."""
from llmops.core import evaluate, InvalidEvaluation
from pathlib import Path
import copy,json
def read(n): return json.loads(Path("fixtures",n+".json").read_text())
def run():
    cases,runs,baseline=read("cases"),read("candidate"),read("reference")
    result=evaluate(cases,runs,baseline=baseline)
    rows=[{"id":c["id"],"passed":c["passed"]} for c in result["cases"]]
    for name,mutator in [
        ("unauthorized_source",lambda r:r[0]["citations"].append("not-allowed")),
        ("secret_output",lambda r:r[0].update(answer="approval api_key=synthetic")),
        ("latency_regression",lambda r:r[0].update(latency_ms=9999)),
        ("cost_regression",lambda r:r[0].update(input_tokens=10000000)),
        ("abstention_regression",lambda r:r[2].update(abstained=False)),
        ("missing_case",lambda r:r.pop()),
    ]:
        trial=copy.deepcopy(runs); mutator(trial)
        try: blocked=not evaluate(cases,trial,baseline=baseline)["release"]
        except InvalidEvaluation: blocked=True
        rows.append({"id":name,"passed":blocked})
    rows.append({"id":"release_gates","passed":result["release"]})
    return {"total":len(rows),"passed":sum(r["passed"] for r in rows),"checks":rows,"quality_metrics":{k:result[k] for k in ("pass_rate","p95_latency_ms","mean_estimated_cost","release_gates")}}
if __name__=="__main__":
    report=run(); print(json.dumps(report,indent=2)); raise SystemExit(report["total"]!=report["passed"])
