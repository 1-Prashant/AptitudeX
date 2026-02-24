"""Game state management service."""
import time
from core.question_generator import gen_question
from core.evaluator import evaluate_answer
from core.difficulty_engine import adapt_difficulty


class GameService:
    def __init__(self, difficulty: str, total_questions: int, adaptive: bool = False):
        self.difficulty = difficulty
        self.current_difficulty = difficulty
        self.total_questions = total_questions
        self.adaptive = adaptive
        self.results = []
        self.current_question = None
        self.question_start_time = None
        self.session_start_time = None
        self.streak_correct = 0
        self.streak_wrong = 0
        self._preload_questions()

    def _preload_questions(self):
        """Pre-generate all questions."""
        self.question_queue = []
        seen = set()
        attempts = 0
        while len(self.question_queue) < self.total_questions and attempts < self.total_questions * 10:
            q = gen_question(self.difficulty)
            key = q["question"][:80]
            if key not in seen:
                seen.add(key)
                self.question_queue.append(q)
            attempts += 1

    def start_session(self):
        self.session_start_time = time.time()

    def get_next_question(self) -> dict | None:
        if self.question_queue:
            self.current_question = self.question_queue.pop(0)
            self.question_start_time = time.time()
            return self.current_question
        return None

    def submit_answer(self, user_answer: str) -> dict:
        time_taken = round(time.time() - self.question_start_time, 2)
        correct = evaluate_answer(user_answer, self.current_question["answer"])

        if correct:
            self.streak_correct += 1
            self.streak_wrong = 0
        else:
            self.streak_wrong += 1
            self.streak_correct = 0

        result = {
            "question": self.current_question["question"],
            "user_answer": user_answer,
            "correct_answer": self.current_question["answer"],
            "correct": correct,
            "time_taken": time_taken,
            "topic": self.current_question.get("topic", "Unknown"),
            "difficulty": self.current_question.get("difficulty", self.difficulty),
        }
        self.results.append(result)

        if self.adaptive:
            self.current_difficulty = adapt_difficulty(
                self.current_difficulty, self.streak_correct, self.streak_wrong
            )
            # Refill queue with new difficulty if needed
            if self.question_queue:
                self.question_queue[0] = gen_question(self.current_difficulty)

        return result

    def get_total_elapsed(self) -> float:
        if self.session_start_time is None:
            return 0.0
        return round(time.time() - self.session_start_time, 2)

    def is_complete(self) -> bool:
        return len(self.results) >= self.total_questions

    def questions_done(self) -> int:
        return len(self.results)

    def live_stats(self) -> dict:
        total = len(self.results)
        if total == 0:
            return {"attempted": 0, "correct": 0, "incorrect": 0, "accuracy": 0.0, "speed_qpm": 0.0}
        correct = sum(1 for r in self.results if r["correct"])
        elapsed = self.get_total_elapsed()
        speed = round((total / elapsed) * 60, 2) if elapsed > 0 else 0.0
        return {
            "attempted": total,
            "correct": correct,
            "incorrect": total - correct,
            "accuracy": round(correct / total * 100, 1),
            "speed_qpm": speed,
        }