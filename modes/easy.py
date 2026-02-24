"""Easy mode question generator."""
import random
from operations.basic_ops import generate_easy_expression, percentage, average


EASY_TOPICS = ["Addition", "Subtraction", "Multiplication", "Division", "Percentage", "Average"]


def generate_easy_question():
    topic = random.choice(EASY_TOPICS)

    if topic in ["Addition", "Subtraction", "Multiplication", "Division"]:
        expr, answer = generate_easy_expression()
        return {
            "question": f"Calculate: {expr}",
            "answer": answer,
            "topic": topic,
            "difficulty": "Easy",
            "hint": "Basic arithmetic — compute carefully.",
        }

    elif topic == "Percentage":
        part = random.choice([5, 10, 15, 20, 25, 30, 40, 50, 75])
        whole = random.randint(2, 20) * 100
        _, q_text = percentage(part, whole)
        ans = round((part / 100) * whole, 2)
        return {
            "question": q_text,
            "answer": ans,
            "topic": "Percentage",
            "difficulty": "Easy",
            "hint": "Percentage = (part/100) × whole",
        }

    else:  # Average
        count = random.randint(3, 6)
        nums = [random.randint(10, 100) for _ in range(count)]
        _, q_text = average(nums)
        ans = round(sum(nums) / len(nums), 2)
        return {
            "question": q_text,
            "answer": ans,
            "topic": "Average",
            "difficulty": "Easy",
            "hint": "Average = Sum / Count",
        }