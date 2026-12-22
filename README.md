# Record Audit Kit

Checks a spreadsheet before it reaches a system other people rely on. It finds repeated IDs, missing values, broken email addresses and impossible dates, and it can block an import that falls below your standard.

[![Record Audit Kit in the browser, with problems circled in red](https://raw.githubusercontent.com/NOVALENTI/NOVALENTI/main/workbench/img/audit.png)](https://novalenti-workbench.onrender.com/#audit)

**[Try the browser version](https://novalenti-workbench.onrender.com/#audit)** to repair a messy list by hand. This repository holds the Python command-line tool, which is made for scripts and scheduled jobs.

## Who it’s for

- An operations team checking an export before an import
- An analyst who needs to know how far to trust a file
- A pipeline that should stop when the data is bad

## Quick start

Python 3.11 or later. The tool has no dependencies.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e '.[test]'
record-audit examples/sample_records.csv --key record_id --email email --date created_at
```

```json
{
  "row_count": 4,
  "column_count": 4,
  "duplicate_key_rows": 1,
  "invalid_email_rows": 1,
  "invalid_iso_date_rows": 1,
  "missing_values_by_column": { "created_at": 0, "email": 1, "record_id": 0, "status": 0 }
}
```

Add `--output report.json` to save the result.

## Stop a bad import

```bash
python -m record_audit.quality_gate examples/sample_records.csv \
  --key record_id --email email --date created_at \
  --max-missing 0.05 --max-duplicates 0 --max-invalid 0
```

The command exits with 1 if any limit is broken, so a scheduled job or CI step will stop.

## How it works

```mermaid
flowchart LR
  A[CSV] --> B[Read one row at a time] --> C[Count problems] --> D[JSON report]
  D --> E{Within limits?}
  E -->|yes| F[Exit 0]
  E -->|no| G[Exit 1]
```

- **The report holds counts, not records.** It can be shared without exposing customer details.
- **The source file is never changed.** Repairs belong to a person, or to the browser version, where each one is logged.
- **Memory use depends on the number of unique IDs**, not on file size, because rows are read one at a time.

## Limits

An address can have the right format and still not exist. Dates must be `YYYY-MM-DD`. The file must be UTF-8.

## Tests

```bash
pytest -q
```

Eight tests cover the checks and the limits. The sample records are fictional.

## Rights

© 2026 Valentino Herrera. All rights reserved. You may view and fork this repository under GitHub’s terms. For commercial use or adapted versions, email [valentinoherreraofficial@gmail.com](mailto:valentinoherreraofficial@gmail.com).
