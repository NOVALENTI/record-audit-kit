"""Configurable aggregate quality gates for the existing CSV audit engine."""
import argparse
import json
from pathlib import Path
from .cli import audit_csv

def evaluate(report, max_missing=0.0, max_duplicates=0, max_invalid=0):
    n = report["row_count"]
    if not 0 <= max_missing <= 1 or min(max_duplicates, max_invalid) < 0:
        raise ValueError("Invalid quality thresholds")
    checks = [{"metric": "nonempty_dataset", "observed": n, "passed": n > 0}]
    for column, count in sorted(report["missing_values_by_column"].items()):
        rate = count / n if n else 1.0
        checks.append({"metric": "missing:" + column, "observed": rate,
                       "limit": max_missing, "passed": rate <= max_missing})
    for metric, limit in (("duplicate_key_rows", max_duplicates),
                          ("invalid_email_rows", max_invalid), ("invalid_iso_date_rows", max_invalid)):
        value = report[metric]
        checks.append({"metric": metric, "observed": value, "limit": limit,
                       "passed": value <= limit})
    return {"passed": all(c["passed"] for c in checks), "checks": checks,
            "audit": report}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    p.add_argument("--key", required=True)
    p.add_argument("--email")
    p.add_argument("--date")
    p.add_argument("--max-missing", type=float, default=0.0)
    p.add_argument("--max-duplicates", type=int, default=0)
    p.add_argument("--max-invalid", type=int, default=0)
    a = p.parse_args()
    try:
        result = evaluate(audit_csv(a.csv, a.key, a.email, a.date),
                          a.max_missing, a.max_duplicates, a.max_invalid)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
