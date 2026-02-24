"""Answer evaluation logic."""


def normalize(val):
    """Normalize an answer for comparison."""
    s = str(val).strip().lower().replace(" ", "")
    # Remove leading zeros in fractions like 01/06 → 1/6
    if "/" in s:
        parts = s.split("/")
        try:
            return f"{int(parts[0])}/{int(parts[1])}"
        except Exception:
            return s
    # Try float normalization
    try:
        f = float(s)
        return round(f, 2)
    except Exception:
        return s


def evaluate_answer(user_answer: str, correct_answer) -> bool:
    """Return True if user_answer matches correct_answer."""
    if user_answer is None or user_answer == "":
        return False

    u = normalize(user_answer)
    c = normalize(correct_answer)

    if u == c:
        return True

    # Ratio comparison: 3:2 == 3:2
    if isinstance(u, str) and ":" in u and isinstance(c, str) and ":" in c:
        return u == c

    # Float near-match
    try:
        return abs(float(u) - float(c)) < 0.1
    except Exception:
        return False