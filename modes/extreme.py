"""Expert mode question generator — top-company simulation."""
import random
import math


EXPERT_TOPICS = ["Growth Models", "Venn Diagrams", "Data Sufficiency",
                 "Advanced Probability", "Logical Reasoning", "Optimization",
                 "Pattern Recognition", "Multi-step Reasoning"]


def growth_model():
    variants = ["population", "production", "investment", "bacteria"]
    v = random.choice(variants)
    initial = random.choice([100, 200, 400, 500, 1000, 2000])
    rate = random.choice([10, 15, 20, 25, 30, 50])
    years = random.randint(2, 4)
    final = round(initial * ((1 + rate / 100) ** years), 2)

    if v == "population":
        q = (f"A town's population is {initial}. It grows at {rate}% per year. "
             f"What will the population be after {years} years? (Round to 2 decimal places)")
    elif v == "production":
        q = (f"A company's initial production is {initial} units. "
             f"It increases by {rate}% every year. "
             f"What will production be after {years} years? (Round to 2 decimal places)")
    elif v == "investment":
        q = (f"An investment of ₹{initial} grows at {rate}% per annum compounded annually. "
             f"What is the value after {years} years? (Round to 2 decimal places)")
    else:
        q = (f"A bacteria culture starts with {initial} cells and doubles every hour "
             f"(i.e., grows at 100% per hour). How many cells after {years} hours?")
        rate = 100
        final = initial * (2 ** years)

    return q, final, "A = P × (1 + r/100)^t"


def venn_diagram():
    total = random.randint(50, 200)
    a_only = random.randint(10, 30)
    b_only = random.randint(10, 30)
    both = random.randint(5, 20)
    neither = total - a_only - b_only - both
    if neither < 0:
        neither = 0
        total = a_only + b_only + both

    subject_a = random.choice(["Cricket", "Football", "Chess", "Swimming", "Tennis"])
    subject_b = random.choice(["Badminton", "Basketball", "Volleyball", "Hockey"])

    question_type = random.choice(["either", "only_a", "neither"])
    if question_type == "either":
        ans = a_only + b_only + both
        q = (f"In a group of {total} students, {a_only + both} play {subject_a}, "
             f"{b_only + both} play {subject_b}, and {both} play both. "
             f"How many students play either {subject_a} or {subject_b}?")
    elif question_type == "only_a":
        ans = a_only
        q = (f"In a group of {total} students, {a_only + both} play {subject_a}, "
             f"{b_only + both} play {subject_b}, and {both} play both. "
             f"How many play only {subject_a}?")
    else:
        ans = neither
        q = (f"In a group of {total} students, {a_only + both} play {subject_a}, "
             f"{b_only + both} play {subject_b}, and {both} play both. "
             f"How many play neither?")

    return q, ans, "Use: |A∪B| = |A| + |B| - |A∩B|"


def advanced_probability():
    variant = random.choice(["two_dice", "birthday", "defective"])

    if variant == "two_dice":
        target = random.randint(2, 12)
        # Count ways to get target with 2 dice
        ways = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == target)
        total = 36
        from math import gcd
        g = gcd(ways, total)
        q = f"Two fair dice are thrown. What is the probability that the sum is {target}? (Answer as fraction)"
        ans = f"{ways // g}/{total // g}"
        return q, ans, "P = favourable/total. Total outcomes for 2 dice = 36."

    elif variant == "defective":
        total_items = random.randint(10, 20)
        defective = random.randint(2, 5)
        good = total_items - defective
        # Probability of picking 1 defective from total
        from math import gcd
        g = gcd(defective, total_items)
        q = (f"A box has {total_items} items, of which {defective} are defective. "
             f"One item is picked at random. What is the probability it is defective? (Answer as fraction)")
        ans = f"{defective // g}/{total_items // g}"
        return q, ans, "P(defective) = defective items / total items"

    else:
        n = random.randint(3, 6)
        q = (f"A bag contains {n} red and {n} blue balls. Two balls are drawn without replacement. "
             f"What is the probability both are red? (Answer as fraction)")
        ways_red = math.comb(n, 2)
        ways_total = math.comb(2 * n, 2)
        from math import gcd
        g = gcd(ways_red, ways_total)
        ans = f"{ways_red // g}/{ways_total // g}"
        return q, ans, "P = C(n_red,2) / C(n_total,2)"


def logical_age_problem():
    age_a = random.randint(10, 30)
    diff = random.randint(2, 10)
    age_b = age_a + diff
    years = random.randint(2, 8)
    variant = random.choice(["sum_future", "ratio_past"])

    if variant == "sum_future":
        future_sum = (age_a + years) + (age_b + years)
        q = (f"A is {age_a} years old and B is {diff} years older than A. "
             f"What will be the sum of their ages after {years} years?")
        ans = future_sum
    else:
        past_a = age_a - years
        past_b = age_b - years
        if past_a <= 0:
            past_a, past_b, years = age_a - 1, age_b - 1, 1
        from math import gcd
        g = gcd(past_a, past_b)
        q = (f"Present ages of A and B are {age_a} and {age_b} years. "
             f"What was the ratio of their ages {years} years ago?")
        ans = f"{past_a // g}:{past_b // g}"

    return q, ans, "Substitute and compute step by step."


def multi_step_percentage():
    original = random.randint(500, 2000) // 100 * 100
    inc1 = random.randint(10, 30)
    dec1 = random.randint(5, 25)
    after_inc = original * (1 + inc1 / 100)
    final = round(after_inc * (1 - dec1 / 100), 2)
    q = (f"A price of ₹{original} is first increased by {inc1}% and then decreased by {dec1}%. "
         f"What is the final price? (Round to 2 decimal places)")
    return q, final, "Apply % changes sequentially: new = old × (1+r/100)"


def generate_expert_question():
    topic = random.choice(EXPERT_TOPICS)

    if topic == "Growth Models":
        q, ans, hint = growth_model()
    elif topic == "Venn Diagrams":
        q, ans, hint = venn_diagram()
    elif topic == "Advanced Probability":
        q, ans, hint = advanced_probability()
    elif topic == "Logical Reasoning":
        q, ans, hint = logical_age_problem()
    elif topic == "Multi-step Reasoning":
        q, ans, hint = multi_step_percentage()
    elif topic == "Optimization":
        # Reuse growth model as optimization
        q, ans, hint = growth_model()
        topic = "Growth Models"
    elif topic == "Pattern Recognition":
        from operations.number_theory import number_series
        q, ans = number_series()
        hint = "Identify the pattern: arithmetic/geometric/power series."
    else:  # Data Sufficiency / Venn
        q, ans, hint = venn_diagram()
        topic = "Venn Diagrams"

    return {
        "question": q,
        "answer": ans,
        "topic": topic,
        "difficulty": "Expert",
        "hint": hint,
    }