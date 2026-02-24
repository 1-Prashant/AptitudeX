"""Input validation utilities."""
import re


def is_valid_answer(answer: str) -> bool:
    """Check if the answer string is in a valid format."""
    if not answer or not answer.strip():
        return False
    s = answer.strip()
    # Number (int or float)
    if re.match(r'^-?\d+(\.\d+)?$', s):
        return True
    # Fraction like 1/6
    if re.match(r'^\d+/\d+$', s):
        return True
    # Ratio like 3:2
    if re.match(r'^\d+:\d+$', s):
        return True
    return False


def sanitize_input(answer: str) -> str:
    return answer.strip() if answer else ""