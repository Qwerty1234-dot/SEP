"""
Experiment 13 - Simple Calculator (the unit under test)

Each function is one "unit". Every function checks its inputs and raises a
clear error instead of crashing or returning a wrong answer.
"""
import math


def _check_numbers(*values):
    """Raise TypeError if any value is not an int or float (bool is rejected too)."""
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError("Inputs must be numbers")


def add(a, b):
    _check_numbers(a, b)
    return a + b


def subtract(a, b):
    _check_numbers(a, b)
    return a - b


def multiply(a, b):
    _check_numbers(a, b)
    return a * b


def divide(a, b):
    _check_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def modulus(a, b):
    _check_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus by zero")
    return a % b


def power(a, b):
    _check_numbers(a, b)
    if a == 0 and b < 0:
        raise ZeroDivisionError("0 cannot be raised to a negative power")
    return a ** b          # float results that are too large raise OverflowError


def square_root(a):
    _check_numbers(a)
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(a)


if __name__ == "__main__":
    # small interactive demo
    ops = {"+": add, "-": subtract, "*": multiply, "/": divide, "%": modulus, "^": power}
    print("Simple Calculator  (operators: + - * / % ^, or 'sqrt')")
    op = input("Operator: ").strip()
    try:
        if op == "sqrt":
            print("Result:", square_root(float(input("Number: "))))
        else:
            x = float(input("First number: "))
            y = float(input("Second number: "))
            print("Result:", ops[op](x, y))
    except (ValueError, ZeroDivisionError, OverflowError, TypeError, KeyError) as e:
        print("Error:", e)
