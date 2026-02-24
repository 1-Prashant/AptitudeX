"""Leaderboard read/write service."""
import json
import os
from datetime import datetime

LEADERBOARD_FILE = "data/leaderboard.json"


def load_leaderboard() -> list:
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    try:
        with open(LEADERBOARD_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []


def save_entry(name: str, score: int, difficulty: str, accuracy: float,
               speed: float, total_time: float):
    board = load_leaderboard()
    entry = {
        "name": name,
        "score": score,
        "difficulty": difficulty,
        "accuracy": accuracy,
        "speed_qpm": speed,
        "total_time": total_time,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    board.append(entry)
    # Keep top 50 per difficulty
    board.sort(key=lambda x: x["score"], reverse=True)
    board = board[:100]
    os.makedirs("data", exist_ok=True)
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(board, f, indent=2)


def get_top(n: int = 10, difficulty: str = None) -> list:
    board = load_leaderboard()
    if difficulty:
        board = [e for e in board if e.get("difficulty") == difficulty]
    board.sort(key=lambda x: x["score"], reverse=True)
    return board[:n]