"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    # Set initial values to be returned
    status = "ERROR"
    result = ""
    error_code = "UNKNOWN_OPERATION"
    valid_operations = ["add", "subtract", "multiply", "divide"]
    
    # Process calculation and set actual values to be returned
    try:
        # Remove whitespace around the operation
        operation_formatted = operation.strip()
        # Return early if the operation is not valid
        if not operation_formatted in valid_operations:
            return (status, result, error_code)
        # Strip whitespace around the numerical inputs and cast to floats
        a_float = float(a_text.strip())
        b_float = float(b_text.strip())
        # Perform operations
        if operation_formatted == "add":
            result = add(a_float, b_float)
            status = "OK"
            error_code = ""
        elif operation_formatted == "subtract":
            result = subtract(a_float, b_float)
            status = "OK"
            error_code = ""
        elif operation_formatted == "multiply":
            result = multiply(a_float, b_float)
            status = "OK"
            error_code = ""
        elif operation_formatted == "divide":
            if b_float == 0:
                return ("ERROR", "", "DIVISION_BY_ZERO")
            result = divide(a_float, b_float)
            status = "OK"
            error_code = ""
    # Return with error_code INVALID_NUMBER if unable to cast numerical inputs to floats
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")
    # Return any valid calculations
    return (status, result, error_code)