from record_audit.quality_gate import evaluate

def test_quality_thresholds():
    report = {"row_count":10, "missing_values_by_column":{"email":1},
              "duplicate_key_rows":0,"invalid_email_rows":0,"invalid_iso_date_rows":0}
    assert evaluate(report, max_missing=.1)["passed"]
    assert not evaluate(report, max_missing=.09)["passed"]

def test_empty_dataset_fails():
    report = {"row_count":0, "missing_values_by_column":{},
              "duplicate_key_rows":0,"invalid_email_rows":0,"invalid_iso_date_rows":0}
    assert not evaluate(report)["passed"]
