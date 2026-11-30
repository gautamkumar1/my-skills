#!/usr/bin/env python3
"""Validate the nine-check gate for a microtool assessment (stdlib only)."""
import argparse
import json
import sys

STATUSES = {"PASS", "FAIL", "PARTIAL", "UNVERIFIED"}


def validate(report):
    if not isinstance(report, dict):
        raise ValueError("Report must be an object")
    for key in ("candidate", "market"):
        if not isinstance(report.get(key), str) or not report[key].strip():
            raise ValueError(f"Missing {key}")
    checks = report.get("checks")
    if not isinstance(checks, list) or len(checks) != 9:
        raise ValueError("Exactly nine checks are required")
    ids = set()
    statuses = []
    for row in checks:
        if not isinstance(row, dict):
            raise ValueError("Check must be an object")
        i, status, evidence = row.get("id"), row.get("status"), row.get("evidence")
        if type(i) is not int or i not in range(1, 10) or i in ids:
            raise ValueError(f"Invalid or duplicate check ID: {i}")
        ids.add(i)
        if not isinstance(status, str) or status not in STATUSES:
            raise ValueError(f"Invalid status for check {i}: {status}")
        if not isinstance(evidence, list) or not evidence or any(not isinstance(e, str) or not e.strip() for e in evidence):
            raise ValueError(f"Check {i} requires nonempty evidence or a missing-evidence explanation")
        statuses.append(status)
    verdict = "REJECT" if "FAIL" in statuses else "BUILD" if all(s == "PASS" for s in statuses) else "INVESTIGATE"
    if report.get("verdict") != verdict:
        raise ValueError(f"Verdict must be {verdict}, not {report.get('verdict')}")
    return verdict


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report")
    args = parser.parse_args()
    try:
        with open(args.report, encoding="utf-8") as f:
            report = json.load(f)
        print(f"VALID: {validate(report)}")
    except (OSError, ValueError, TypeError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
