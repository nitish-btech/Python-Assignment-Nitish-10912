# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 2
# Question Number: 2.2

"""
Fault-Tolerant Scientific Calculator & Logger
A calculator that handles errors and stores them in a log file.
"""

import math
import os
from datetime import datetime

LOG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "calculator_log.txt"
)


class CalculatorError(Exception):
    """Custom exception for calculator related problems."""


# Logger

def write_log(level, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] [{level}] {message}\n")

    except OSError as error:
        print("Warning: could not write to log file:", error)


def show_log(last_n=15):
    if not os.path.exists(LOG_FILE):
        print("No log file yet.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    print(f"\n--- Last {min(last_n, len(lines))} log entries ---")

    for line in lines[-last_n:]:
        print(line.rstrip())


def clear_log():
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("")

    print("Log cleared.")


# Calculator operations

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(a, b):
    return math.pow(a, b)


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Modulus by zero")
    return a % b


def square_root(a):
    if a < 0:
        raise ValueError("Square root of a negative number is not real")
    return math.sqrt(a)


def logarithm(a, base=10):
    if a <= 0:
        raise ValueError("Logarithm needs a positive number")
    return math.log(a, base)


def natural_log(a):
    if a <= 0:
        raise ValueError("Natural log needs a positive number")
    return math.log(a)


def sine(deg):
    return math.sin(math.radians(deg))


def cosine(deg):
    return math.cos(math.radians(deg))


def tangent(deg):
    if (deg - 90) % 180 == 0:
        raise ValueError("tan is undefined at this angle")
    return math.tan(math.radians(deg))


def factorial(a):
    if a < 0 or a != int(a):
        raise ValueError("Factorial needs a non-negative whole number")

    if a > 170:
        raise OverflowError("Number too large for factorial")

    return math.factorial(int(a))


def exponential(a):
    return math.exp(a)


# Input helpers

def get_number(prompt):
    text = input(prompt).strip()

    try:
        return float(text)

    except ValueError:
        raise CalculatorError(f"'{text}' is not a valid number")


def show_result(label, result):
    result = round(result, 10)

    if result == int(result) and abs(result) < 1e15:
        print(f"Result: {label} = {int(result)}")
    else:
        print(f"Result: {label} = {result:.8g}")


def run_operation(choice, memory):
    binary_ops = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
        "5": ("^", power),
        "6": ("%", modulus),
    }

    unary_ops = {
        "7": ("sqrt", square_root),
        "8": ("log10", logarithm),
        "9": ("ln", natural_log),
        "10": ("sin(deg)", sine),
        "11": ("cos(deg)", cosine),
        "12": ("tan(deg)", tangent),
        "13": ("factorial", factorial),
        "14": ("exp", exponential),
    }

    if choice in binary_ops:
        symbol, function = binary_ops[choice]

        a = get_number("Enter first number : ")
        b = get_number("Enter second number: ")

        result = function(a, b)
        label = f"{a:g} {symbol} {b:g}"

    elif choice in unary_ops:
        name, function = unary_ops[choice]

        a = get_number("Enter number: ")
        result = function(a)
        label = f"{name}({a:g})"

    else:
        raise CalculatorError("Invalid menu choice")

    result = round(result, 10)

    show_result(label, result)
    write_log("INFO", f"{label} = {result:g}")

    return result


# Main program

def main():
    print("=" * 50)
    print(" FAULT-TOLERANT SCIENTIFIC CALCULATOR")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    write_log("INFO", "Calculator started")
    memory = 0.0

    while True:
        print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Modulus")
        print("7.Sqrt 8.Log10 9.Ln 10.Sin 11.Cos 12.Tan 13.Factorial 14.Exp")
        print("15.Show last result (memory)   16.Recall memory")
        print("17.View log   18.Clear log   0.Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            write_log("INFO", "Calculator closed")
            print("Thank you! Goodbye.")
            break

        if choice == "15":
            print(f"Memory stores: {memory}")
            continue

        if choice == "16":
            print(f"Memory value: {memory}")
            continue

        if choice == "17":
            show_log()
            continue

        if choice == "18":
            clear_log()
            continue

        try:
            memory = run_operation(choice, memory)

        except ZeroDivisionError as error:
            print("Math Error:", error)
            write_log("ERROR", f"ZeroDivisionError: {error}")

        except ValueError as error:
            print("Value Error:", error)
            write_log("ERROR", f"ValueError: {error}")

        except OverflowError as error:
            print("Overflow Error:", error)
            write_log("ERROR", f"OverflowError: {error}")

        except CalculatorError as error:
            print("Input Error:", error)
            write_log("WARNING", f"CalculatorError: {error}")

        except Exception as error:
            print("Unexpected error:", error)
            write_log("CRITICAL", f"Unexpected error: {error}")


if __name__ == "__main__":
    main()