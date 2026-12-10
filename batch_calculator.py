"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide

def validation(text):       # Adding validation
    if text =="":
        return None
    try:
        intval = int(text)
        return intval
    except ValueError:
        pass
    
    try:
        floatval = float(text)
        return floatval
    except ValueError:
        pass
    
    return None

def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    operation = operation.strip()
    a_text = a_text.strip()
    b_text = b_text.strip()

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    aVal = validation(a_text)
    bVal = validation(b_text)

    if aVal is None or bVal is None:
        return ("ERROR", "", "INVALID_NUMBER")

    if operation == "divide" and bVal == 0:
        return("ERROR", "", "DIVISION_BY_ZERO")

    result = operations[operation](aVal, bVal)
    return ("OK", result, "")