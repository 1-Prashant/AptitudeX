"""Medium mode question generator."""
import random
from operations.advanced_ops import (profit_loss, simple_interest,
                                     ratio_proportion, time_work,
                                     speed_distance_time, modulus_factor)


MEDIUM_TOPICS = ["Profit & Loss", "Simple Interest", "Ratio", "Time & Work",
                 "Speed-Distance", "Modulus"]


def generate_medium_question():
    topic = random.choice(MEDIUM_TOPICS)

    if topic == "Profit & Loss":
        q, ans = profit_loss()
        hint = "SP = CP × (1 ± profit%/100)"
    elif topic == "Simple Interest":
        q, ans = simple_interest()
        hint = "SI = P × R × T / 100"
    elif topic == "Ratio":
        q, ans = ratio_proportion()
        hint = "Divide total in given ratio parts."
    elif topic == "Time & Work":
        q, ans = time_work()
        hint = "Combined rate = 1/A + 1/B; Time = 1/rate"
    elif topic == "Speed-Distance":
        q, ans = speed_distance_time()
        hint = "Distance = Speed × Time"
    else:
        q, ans = modulus_factor()
        hint = "Remainder = dividend - (quotient × divisor)"

    return {
        "question": q,
        "answer": ans,
        "topic": topic,
        "difficulty": "Medium",
        "hint": hint,
    }