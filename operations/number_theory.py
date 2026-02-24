"""Number theory problems."""
import random
import math


def number_series():
    """Generate a number series with missing term."""
    pattern = random.choice(["arithmetic", "geometric", "squares", "cubes", "fibonacci_like"])

    if pattern == "arithmetic":
        start = random.randint(1, 20)
        diff = random.randint(2, 15)
        series = [start + i * diff for i in range(6)]
        missing_idx = random.randint(2, 5)
        ans = series[missing_idx]
        visible = series[:missing_idx] + ["?"] + series[missing_idx + 1:]
        q = f"Find the missing number in the series: {', '.join(map(str, visible))}"
        return q, ans

    elif pattern == "geometric":
        start = random.randint(1, 5)
        ratio = random.randint(2, 4)
        series = [start * (ratio ** i) for i in range(6)]
        missing_idx = random.randint(2, 5)
        ans = series[missing_idx]
        visible = series[:missing_idx] + ["?"] + series[missing_idx + 1:]
        q = f"Find the missing number in the series: {', '.join(map(str, visible))}"
        return q, ans

    elif pattern == "squares":
        start = random.randint(1, 5)
        series = [(start + i) ** 2 for i in range(6)]
        missing_idx = random.randint(2, 5)
        ans = series[missing_idx]
        visible = series[:missing_idx] + ["?"] + series[missing_idx + 1:]
        q = f"Find the missing number in the series: {', '.join(map(str, visible))}"
        return q, ans

    elif pattern == "cubes":
        series = [i ** 3 for i in range(1, 7)]
        missing_idx = random.randint(2, 5)
        ans = series[missing_idx]
        visible = series[:missing_idx] + ["?"] + series[missing_idx + 1:]
        q = f"Find the missing number in the series: {', '.join(map(str, visible))}"
        return q, ans

    else:  # fibonacci_like
        a, b = random.randint(1, 5), random.randint(1, 5)
        series = [a, b]
        for _ in range(4):
            series.append(series[-1] + series[-2])
        missing_idx = random.randint(2, 5)
        ans = series[missing_idx]
        visible = series[:missing_idx] + ["?"] + series[missing_idx + 1:]
        q = f"Find the missing number in the series: {', '.join(map(str, visible))}"
        return q, ans


def digit_problem():
    """Sum of digits, digit reversal problems."""
    variant = random.choice(["digit_sum", "reverse"])
    if variant == "digit_sum":
        n = random.randint(100, 9999)
        ans = sum(int(d) for d in str(n))
        q = f"What is the sum of digits of {n}?"
        return q, ans
    else:
        n = random.randint(10, 999)
        rev = int(str(n)[::-1])
        diff = abs(n - rev)
        q = f"A two-or-three-digit number is {n}. What is the absolute difference between the number and its digit-reversed form?"
        return q, diff