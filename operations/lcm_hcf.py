"""LCM and HCF operations."""
import random
import math


def lcm_problem():
    a = random.randint(4, 30)
    b = random.randint(4, 30)
    ans = math.lcm(a, b)
    q = f"Find the LCM of {a} and {b}."
    return q, ans


def hcf_problem():
    # Generate numbers that share a common factor for cleaner problems
    g = random.randint(2, 10)
    a = g * random.randint(2, 10)
    b = g * random.randint(2, 10)
    ans = math.gcd(a, b)
    q = f"Find the HCF (GCD) of {a} and {b}."
    return q, ans


def lcm_word_problem():
    a = random.randint(3, 15)
    b = random.randint(3, 15)
    lcm_val = math.lcm(a, b)
    q = (f"Two bells ring at intervals of {a} minutes and {b} minutes respectively. "
         f"If they ring together at 12:00 noon, after how many minutes will they ring together again?")
    return q, lcm_val


def hcf_word_problem():
    g = random.randint(3, 12)
    a = g * random.randint(2, 8)
    b = g * random.randint(2, 8)
    ans = math.gcd(a, b)
    q = (f"Find the largest number that divides both {a} and {b} exactly.")
    return q, ans