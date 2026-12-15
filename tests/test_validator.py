from validators.result_validator import validate_results

def test_validator_accepts_structured_results():
    status, _ = validate_results([{"A": 10, "B": 20}], "count by team")
    assert status == "valid"

def test_validator_rejects_empty_results():
    status, _ = validate_results([], "count by team")
    assert status == "invalid"
