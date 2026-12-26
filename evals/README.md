# Release evaluation

Run from the repository root:

```bash
python -m evals.run
```

The versioned cases and deterministic runner produce JSON with explicit pass/fail results. A mismatch returns a non-zero exit code and fails CI. Fixtures are synthetic and offline; the results are not a live-model benchmark or a production assurance claim. Review failures before changing a baseline; add a regression case for each defect.
