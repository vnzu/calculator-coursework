import pytest
from batch_calculator import process_calculation

# Standard tests

# Addition
def test_add():
    result = process_calculation("add", "4", "6")
    assert result[0] == "OK"
    assert result[1] == 10
    assert result[2] == ""
def test_add_decimal():
    result = process_calculation("add", "4", "2.5")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(6.5)
    assert result[2] == ""
# Subtraction
def test_subtract_negative_input():
    result = process_calculation("subtract", "4", "-2")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(6)
    assert result[2] == ""
def test_subtract_negative_result():
    result = process_calculation("subtract", "4", "6")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(-2)
    assert result[2] == ""
def test_subtract_decimal_input():
    result = process_calculation("subtract", "4", "2.5")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(1.5)
    assert result[2] == ""
# Multiplication
def test_multiply():
    result = process_calculation("multiply", "7", "6")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(42)
    assert result[2] == ""
def test_multiply_less_than_one_input():
    result = process_calculation("multiply", "7", "0.1")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(0.7)
    assert result[2] == ""
# Division
def test_division():
    result = process_calculation("divide", "12", "3")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(4)
    assert result[2] == ""
def test_division_decimal_result():
    result = process_calculation("divide", "12", "9")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(1.33333333333333333)
    assert result[2] == ""
def test_division_negative_decimal_result():
    result = process_calculation("divide", "12", "-9")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(-1.33333333333333333)
    assert result[2] == ""
def test_division_less_than_one_input():
    result = process_calculation("divide", "7", "0.1")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(70)
    assert result[2] == ""


# Formatting tests

def test_whitespace():
    result = process_calculation(" add", "2 ", " 3 ")
    assert result[0] == "OK"
    assert result[1] == pytest.approx(5)
    assert result[2] == ""


# Error tests

# UNKNOWN_OPERATION
def test_unknown_operation():
    result = process_calculation("power", "2", "3")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "UNKNOWN_OPERATION"
# DIVISION_BY_ZERO    
def test_division_by_zero():
    result = process_calculation("divide", "2", "0")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "DIVISION_BY_ZERO"
# DIVISION_BY_ZERO with decimal inputs 
def test_division_by_zero_decimal_inputs():
    result = process_calculation("divide", "2.1", "0.0")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "DIVISION_BY_ZERO"
# INVALID_NUMBER
def test_invalid_number():
    result = process_calculation("add", "2", "test")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "INVALID_NUMBER"


# Multi-error tests

# UNKNOWN_OPERATION should be returned instead of INVALID_NUMBER
def test_unknown_operation_invalid_number():
    result = process_calculation("test_operation", "2", "test")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "UNKNOWN_OPERATION"
# INVALID_NUMBER should be returned instead of DIVISION_BY_ZERO 
def test_invalid_number_division_by_zero():
    result = process_calculation("divide", "test", "0")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "INVALID_NUMBER"
# Empty operand
def test_empty_operand():
    result = process_calculation("divide", "", "1")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "INVALID_NUMBER"
# Empty operation
def test_empty_operation():
    result = process_calculation("", "5", "1")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "UNKNOWN_OPERATION"
# Case-sensitivity
def test_case_sensitivity():
    result = process_calculation("ADD", "5", "3")
    assert result[0] == "ERROR"
    assert result[1] == ""
    assert result[2] == "UNKNOWN_OPERATION"
# DIVISION_BY_ZERO potentially occurring along with UNKNOWN_OPERATION is impossible so cannot test for this