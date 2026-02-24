"""Adaptive difficulty engine."""

LEVEL_ORDER = ["Easy", "Medium", "Hard", "Expert"]
UPGRADE_STREAK = 3   # consecutive correct to go up
DOWNGRADE_STREAK = 3  # consecutive wrong to go down


def adapt_difficulty(current: str, streak_correct: int, streak_wrong: int) -> str:
    """Return adjusted difficulty based on recent performance."""
    idx = LEVEL_ORDER.index(current)

    if streak_correct >= UPGRADE_STREAK and idx < len(LEVEL_ORDER) - 1:
        return LEVEL_ORDER[idx + 1]
    if streak_wrong >= DOWNGRADE_STREAK and idx > 0:
        return LEVEL_ORDER[idx - 1]
    return current