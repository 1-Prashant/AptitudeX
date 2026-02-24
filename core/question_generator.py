"""Central question dispatcher."""
from modes import (generate_easy_question, generate_medium_question,
                   generate_hard_question, generate_expert_question)


GENERATORS = {
    "Easy": generate_easy_question,
    "Medium": generate_medium_question,
    "Hard": generate_hard_question,
    "Expert": generate_expert_question,
}


def generate_question(difficulty: str) -> dict:
    """Generate a question dict for the given difficulty."""
    gen = GENERATORS.get(difficulty, generate_easy_question)
    return gen()


def generate_question_set(difficulty: str, count: int) -> list:
    """Pre-generate a set of questions (avoids re-generation lag)."""
    questions = []
    seen = set()
    attempts = 0
    while len(questions) < count and attempts < count * 5:
        q = gen_question(difficulty)
        key = q["question"][:60]
        if key not in seen:
            seen.add(key)
            questions.append(q)
        attempts += 1
    return questions


def gen_question(difficulty):
    gen = GENERATORS.get(difficulty, generate_easy_question)
    return gen()