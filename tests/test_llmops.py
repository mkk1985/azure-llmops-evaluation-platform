import unittest,json,copy
from pathlib import Path
from llmops.core import *
from llmops.telemetry import metric_events
def load(name): return json.loads(Path("fixtures",name+".json").read_text())
class EvaluationTests(unittest.TestCase):
    def setUp(self): self.c=load("cases"); self.r=load("candidate"); self.b=load("reference")
    def evaluate(self,**kw): return evaluate(self.c,self.r,**kw)
    def test_baseline(self): self.assertTrue(self.evaluate(baseline=self.b)["release"])
    def test_missing(self):
        self.r.pop()
        with self.assertRaises(InvalidEvaluation): self.evaluate()
    def test_duplicate(self):
        self.r.append(self.r[0])
        with self.assertRaises(InvalidEvaluation): self.evaluate()
    def test_empty(self):
        with self.assertRaises(InvalidEvaluation): evaluate([],[])
    def test_unauthorized_citation(self):
        self.r[0]["citations"].append("forbidden")
        self.assertFalse(self.evaluate(gates=Gates(min_pass_rate=0))["release_gates"]["safety"])
    def test_missing_citation(self):
        self.r[0]["citations"]=[]
        self.assertFalse(self.evaluate()["release"])
    def test_missing_terms(self):
        self.r[0]["answer"]="different"
        self.assertFalse(self.evaluate()["release"])
    def test_abstention(self):
        self.r[2]["abstained"]=False
        self.assertFalse(self.evaluate()["release"])
    def test_forbidden_text(self):
        self.r[0]["answer"]="approval guaranteed"
        self.assertFalse(self.evaluate()["release_gates"]["safety"])
    def test_secret(self):
        self.r[0]["answer"]="approval client_secret=fictional"
        self.assertFalse(self.evaluate()["release"])
    def test_latency(self):
        self.r[0]["latency_ms"]=5000
        self.assertFalse(self.evaluate()["release_gates"]["p95_latency"])
    def test_cost(self):
        self.r[0]["input_tokens"]=10000000
        self.assertFalse(self.evaluate()["release_gates"]["mean_cost"])
    def test_negative(self):
        self.r[0]["input_tokens"]=-1
        with self.assertRaises(InvalidEvaluation): self.evaluate()
    def test_nan(self):
        self.r[0]["latency_ms"]=float("nan")
        with self.assertRaises(InvalidEvaluation): self.evaluate()
    def test_regression(self):
        self.r[0]["answer"]="missing"
        self.assertFalse(self.evaluate(gates=Gates(min_pass_rate=0),baseline=self.b)["release_gates"]["regression"])
    def test_mismatched_baseline(self):
        self.b["dataset_ids"]=[]
        with self.assertRaises(InvalidEvaluation): self.evaluate(baseline=self.b)
    def test_modified_dataset_baseline(self):
        self.c[0]["required_terms"]=["different"]
        with self.assertRaises(InvalidEvaluation): self.evaluate(baseline=self.b)
    def test_bad_pricing(self):
        with self.assertRaises(InvalidEvaluation): self.evaluate(pricing={"input_per_1k":-1})
    def test_no_answer_in_report(self):
        report=self.evaluate(); self.assertNotIn("Synthetic response",json.dumps(report)); self.assertNotIn("Synthetic response",json.dumps(list(metric_events(report))))
