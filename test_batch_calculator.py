import pytest
from batch_calculator import process_calculation


def test_addition():
    assert process_calculation("add", "5", "3") == ("OK", 8, "")

def test_subtraction():
    assert process_calculation("subtract", "5", "3") == ("OK", 2, "")

def test_multiplication():
    assert process_calculation("multiply", "5", "3") == ("OK", 15, "")

def test_division():
    assert process_calculation("divide", "6", "3") == ("OK", 2, "")

def test_negative_numbers():
    assert process_calculation("add", "-5", "3") == ("OK", -2, "")

def test_decimal_numbers():
    assert process_calculation("add", "2.5", "3.5") == ("OK", 6.0, "")

def test_whitespace():
    assert process_calculation("add", " 5 ", " 3 ") == ("OK", 8, "")

def test_unknown_operation():
    assert process_calculation("hello", "5", "3") == (
        "ERROR", "", "UNKNOWN_OPERATION"
    )

def test_invalid_number():
    assert process_calculation("add", "abc", "3") == (
        "ERROR", "", "INVALID_NUMBER"
    )

def test_divide_zero():
    assert process_calculation("divide", "5", "0") == (
        "ERROR", "", "DIVISION_BY_ZERO"
    )

def test_error_order():
    assert process_calculation("hello", "abc", "3") == (
        "ERROR", "", "UNKNOWN_OPERATION"
    )

@pytest.mark.parametrize("operation, a, b, expected", [
    ("divide", "2", "2", 1),
    ("add", "1", "1", 2),
    ("subtract", "10", "2", 8),
    ("divide", "5", "2", 2.5)
    ])

def test_smoke(operation, a, b, expected):
    assert process_calculation(operation, a, b)[1] == expected