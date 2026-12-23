#!/usr/bin/env python3
"""evalbench-lite (MIT) - Zero-dependency Python 3.9+ offline LLM prompt cassette evaluator.

Free open-source lite edition of EvalBench Kit (https://nutty230.gumroad.com/l/evalbench-kit).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple


def check_assertion(spec: Dict[str, Any], output: str) -> Tuple[bool, str]:
    kind = str(spec.get("type", "")).lower()
    if kind == "exact":
        expected = str(spec.get("value", ""))
        ok = output.strip().lower() == expected.strip().lower()
        return ok, "exact ok" if ok else f"expected {expected!r}, got {output.strip()!r}"
    if kind == "contains":
        needle = str(spec.get("value", ""))
        negate = bool(spec.get("negate", False))
        found = needle.lower() in output.lower()
        ok = (not found) if negate else found
        return ok, f"contains({needle!r}) ok" if ok else f"contains({needle!r}, negate={negate}) failed"
    if kind == "regex":
        pattern = str(spec.get("pattern", ""))
        ok = re.search(pattern, output, re.IGNORECASE) is not None
        return ok, f"regex ok" if ok else f"regex /{pattern}/ failed"
    if kind == "json_keys":
        try:
            obj = json.loads(output)
        except json.JSONDecodeError as exc:
            return False, f"invalid json: {exc.msg}"
        if not isinstance(obj, dict):
            return False, "expected JSON object"
        missing = [k for k in spec.get("required", []) if k not in obj]
        return (len(missing) == 0), "json keys ok" if not missing else f"missing keys: {missing}"
    return False, f"unsupported assertion: {kind}"


def run_lite(suite: Dict[str, Any], cassette: Dict[str, Any]) -> Dict[str, Any]:
    responses = cassette.get("responses", cassette)
    rows: List[Dict[str, Any]] = []
    for case in suite.get("cases", []):
        cid = str(case["id"])
        out = str(responses.get(cid, {}).get("output", ""))
        checks = [check_assertion(a, out) for a in case.get("assertions", [])]
        passed = all(ok for ok, _ in checks)
        rows.append(
            {
                "id": cid,
                "passed": passed,
                "details": [msg for ok, msg in checks if not ok],
            }
        )
    total = len(rows)
    passed_count = sum(1 for r in rows if r["passed"])
    return {
        "suite": suite.get("name", "lite-suite"),
        "passed": passed_count,
        "total": total,
        "pass_rate": round(passed_count / total, 4) if total else 0.0,
        "results": rows,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="evalbench-lite", description="Minimal offline LLM prompt regression runner (MIT).")
    parser.add_argument("--suite", required=True, help="Path to sample_suite.json")
    parser.add_argument("--cassette", required=True, help="Path to sample_cassette.json")
    parser.add_argument("--min-pass-rate", type=float, default=1.0)
    args = parser.parse_args(argv)

    suite = json.loads(Path(args.suite).read_text(encoding="utf-8"))
    cassette = json.loads(Path(args.cassette).read_text(encoding="utf-8"))
    report = run_lite(suite, cassette)

    print(f"evalbench-lite | suite={report['suite']} | {report['passed']}/{report['total']} passed ({report['pass_rate'] * 100:.1f}%)")
    for r in report["results"]:
        mark = "PASS" if r["passed"] else "FAIL"
        suffix = f" -> {'; '.join(r['details'])}" if r["details"] else ""
        print(f"  [{mark}] {r['id']}{suffix}")

    return 0 if report["pass_rate"] >= args.min_pass_rate else 1


if __name__ == "__main__":
    raise SystemExit(main())
