from batch_calculator import process_calculation

def test_add():
    result = process_calculation("add", "4", "6")
    assert result[0] == "OK"
    assert result[1] == "10"
    assert result[2] == ""