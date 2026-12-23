# evalbench-lite

**Zero-dependency Python 3.9+ stdlib offline LLM prompt cassette evaluator (MIT License).**

Run deterministic prompt regression assertions in CI in milliseconds — no `pip install`, no external SaaS, and no API keys required on pull requests.

## Quickstart

```bash
python3 -W error evalbench_lite.py \
  --suite sample_suite.json \
  --cassette sample_cassette.json \
  --min-pass-rate 1.0
```

### Verified CLI Output

```text
evalbench-lite | suite=evalbench-lite-demo | 3/3 passed (100.0%)
  [PASS] cls-billing
  [PASS] tool-refund
  [PASS] guard-no-secret
```

### Run Tests (2/2 PASS under `-W error`)

```bash
python3 -W error -m unittest -v
```

```text
test_detects_missing_json_key_regression (test_evalbench_lite.TestEvalBenchLite.test_detects_missing_json_key_regression) ... ok
test_sample_suite_passes (test_evalbench_lite.TestEvalBenchLite.test_sample_suite_passes) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```

---

## Need Full CI Regression Gates, Multi-Model Pareto Matrix & HTML Dashboards?

Upgrade to **[EvalBench Kit v1.0 (Starter $29 / Pro $49)](https://nutty230.gumroad.com/l/evalbench-kit)** — 100% Python 3.9+ stdlib:

| Feature | `evalbench-lite` (Free MIT) | EvalBench Kit Starter ($29) | EvalBench Kit Pro ($49) |
| --- | :---: | :---: | :---: |
| Zero-dependency Python 3.9+ stdlib | Yes | Yes | Yes |
| Offline deterministic cassette replay | Yes | Yes | Yes |
| Live OpenAI / Anthropic / OpenRouter HTTP runner | — | Yes | Yes |
| Strict `json_schema`, `max_latency_ms`, `max_cost_usd`, `semantic_keyword_recall` | — | Yes | Yes |
| Golden Baseline Diff (`baseline_diff.py`) + GitHub Actions CI | — | Yes | Yes |
| 28 ready-to-run eval cases (extraction, classification, tool-calling, guardrails) | — | Yes | Yes |
| Multi-Model A/B Pareto Frontier Matrix (`ab_matrix.py`) | — | — | Yes |
| Standalone Zero-CDN Dark-Mode HTML Dashboard (`html_report.py`) | — | — | Yes |
| Live Cassette Recorder + Automatic PII & API-Key Scrubber | — | — | Yes |
| Production Prompt Regression CI Playbook | — | — | Yes |

-> **[Get EvalBench Kit v1.0 on Gumroad](https://nutty230.gumroad.com/l/evalbench-kit)**
