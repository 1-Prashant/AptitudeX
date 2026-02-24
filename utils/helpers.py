"""Miscellaneous helper functions."""


def format_answer_display(ans) -> str:
    """Format the correct answer for display."""
    if isinstance(ans, float) and ans == int(ans):
        return str(int(ans))
    return str(ans)


def get_badge(score: int) -> str:
    if score >= 400:
        return "🥇 Gold"
    elif score >= 200:
        return "🥈 Silver"
    elif score >= 100:
        return "🥉 Bronze"
    else:
        return "📜 Participant"