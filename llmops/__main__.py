import argparse, json
from pathlib import Path
from .core import evaluate, InvalidEvaluation
from .telemetry import metric_events
def main():
    p=argparse.ArgumentParser(); p.add_argument("--cases",default="fixtures/cases.json"); p.add_argument("--runs",default="fixtures/candidate.json"); p.add_argument("--baseline",default="fixtures/reference.json"); args=p.parse_args()
    try:
        report=evaluate(json.loads(Path(args.cases).read_text()),json.loads(Path(args.runs).read_text()),baseline=json.loads(Path(args.baseline).read_text()))
    except (InvalidEvaluation,OSError,ValueError): print('{"release":false,"error":"invalid_evaluation_input"}'); return 1
    report["metrics"]=list(metric_events(report)); print(json.dumps(report,indent=2)); return int(not report["release"])
if __name__=="__main__": raise SystemExit(main())
