"""Scoring and performance analysis."""
from config import DIFFICULTY_CONFIG, PERFORMANCE_THRESHOLDS


def calculate_score(results: list, difficulty: str) -> dict:
    """Calculate comprehensive score from results list."""
    multiplier = DIFFICULTY_CONFIG[difficulty]["score_multiplier"]
    total = len(results)
    correct = sum(1 for r in results if r["correct"])
    incorrect = total - correct
    accuracy = round((correct / total * 100), 1) if total > 0 else 0

    total_time = sum(r["time_taken"] for r in results)
    avg_time = round(total_time / total, 2) if total > 0 else 0
    speed_qpm = round((total / total_time) * 60, 2) if total_time > 0 else 0

    raw_score = correct * multiplier * 10
    time_bonus = max(0, int(1000 / (total_time + 1)))
    final_score = raw_score + time_bonus

    # Topic performance
    topic_stats = {}
    for r in results:
        t = r.get("topic", "Unknown")
        if t not in topic_stats:
            topic_stats[t] = {"correct": 0, "total": 0}
        topic_stats[t]["total"] += 1
        if r["correct"]:
            topic_stats[t]["correct"] += 1

    strong = [t for t, s in topic_stats.items() if s["total"] > 0
              and s["correct"] / s["total"] >= 0.7]
    weak = [t for t, s in topic_stats.items() if s["total"] > 0
            and s["correct"] / s["total"] < 0.5]

    # Performance profile
    pt = PERFORMANCE_THRESHOLDS
    if accuracy >= pt["placement_ready"]["accuracy"] and speed_qpm >= pt["placement_ready"]["speed"]:
        profile = "🏆 Placement Ready"
        profile_color = "#00D4AA"
        profile_msg = "You're crushing it! Apply to top companies with confidence."
    elif accuracy >= pt["needs_speed"]["accuracy"]:
        profile = "🧠 Needs Speed Training"
        profile_color = "#FFB347"
        profile_msg = "Great accuracy! Focus on solving faster."
    elif speed_qpm >= pt["needs_concept"]["speed"]:
        profile = "⚡ Needs Concept Work"
        profile_color = "#FF6B6B"
        profile_msg = "You're fast! But brush up on concepts for accuracy."
    else:
        profile = "📚 Keep Practicing"
        profile_color = "#A855F7"
        profile_msg = "More practice will improve both speed and accuracy!"

    return {
        "total": total,
        "correct": correct,
        "incorrect": incorrect,
        "accuracy": accuracy,
        "total_time": round(total_time, 2),
        "avg_time": avg_time,
        "speed_qpm": speed_qpm,
        "raw_score": raw_score,
        "final_score": final_score,
        "topic_stats": topic_stats,
        "strong_topics": strong,
        "weak_topics": weak,
        "profile": profile,
        "profile_color": profile_color,
        "profile_msg": profile_msg,
    }