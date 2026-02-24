"""Basic arithmetic operations for Easy level."""
import random


def add(a, b):
    return a + b, f"{a} + {b}"


def subtract(a, b):
    return a - b, f"{a} - {b}"


def multiply(a, b):
    return a * b, f"{a} × {b}"


def divide(a, b):
    """Returns integer division question; b is never 0."""
    if b == 0:
        b = 1
    # Make it divide evenly
    a = a * b
    return a // b, f"{a} ÷ {b}"


def percentage(part, whole):
    """What is X% of Y?"""
    if whole == 0:
        whole = 100
    result = round((part / 100) * whole, 2)
    return result, f"What is {part}% of {whole}?"


def average(numbers):
    avg = sum(numbers) / len(numbers)
    num_str = ", ".join(map(str, numbers))
    return round(avg, 2), f"Find the average of: {num_str}"


def generate_easy_expression():
    """Generate a random easy arithmetic expression."""
    ops = [add, subtract, multiply, divide]
    op = random.choice(ops)
    if op in [add, subtract]:
        a, b = random.randint(10, 200), random.randint(10, 200)
    elif op == multiply:
        a, b = random.randint(2, 25), random.randint(2, 25)
    else:
        a, b = random.randint(1, 20), random.randint(1, 12)
    answer, expr = op(a, b)
    return expr, answer