"""Hard mode question generator."""
import random
from operations.advanced_ops import (compound_interest, train_problem,
                                     pipes_cisterns, mixtures_alligation,
                                     probability_basic, permutation_combination)
from operations.lcm_hcf import lcm_word_problem, hcf_word_problem
from operations.number_theory import number_series


HARD_TOPICS = ["Compound Interest", "Train Problems", "Pipes & Cisterns",
               "Mixtures", "Probability", "Permutations", "LCM/HCF", "Number Series"]


def generate_hard_question():
    topic = random.choice(HARD_TOPICS)

    if topic == "Compound Interest":
        q, ans = compound_interest()
        hint = "CI = P × (1 + r/100)^t - P"
    elif topic == "Train Problems":
        q, ans = train_problem()
        hint = "Convert km/h to m/s: × (5/18). Length = Speed × Time"
    elif topic == "Pipes & Cisterns":
        q, ans = pipes_cisterns()
        hint = "Work done per hour = 1/T. Combined = sum of rates."
    elif topic == "Mixtures":
        q, ans = mixtures_alligation()
        hint = "Alligation: ratio = (higher - mean) : (mean - lower)"
    elif topic == "Probability":
        q, ans = probability_basic()
        hint = "P(event) = favourable outcomes / total outcomes"
    elif topic == "Permutations":
        q, ans = permutation_combination()
        hint = "P(n,r) = n!/(n-r)!  |  C(n,r) = n!/r!(n-r)!"
    elif topic == "LCM/HCF":
        fn = random.choice([lcm_word_problem, hcf_word_problem])
        q, ans = fn()
        hint = "LCM × HCF = Product of two numbers"
    else:
        q, ans = number_series()
        hint = "Look for arithmetic/geometric/square/cube patterns."

    return {
        "question": q,
        "answer": ans,
        "topic": topic,
        "difficulty": "Hard",
        "hint": hint,
    }