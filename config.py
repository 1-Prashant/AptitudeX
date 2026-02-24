"""Global configuration for the Aptitude Training Platform."""

APP_TITLE = "AptitudeX — Placement Simulator"
APP_ICON = "⚡"
VERSION = "1.0.0"

DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard", "Expert"]

QUESTION_COUNTS = [5, 10, 15, 20, 25, 30]

DIFFICULTY_CONFIG = {
    "Easy": {
        "color": "#00D4AA",
        "icon": "🟢",
        "description": "Basic arithmetic — build speed",
        "time_limit_per_q": 30,
        "score_multiplier": 1,
    },
    "Medium": {
        "color": "#FFB347",
        "icon": "🟡",
        "description": "Reasoning-based numerical problems",
        "time_limit_per_q": 60,
        "score_multiplier": 2,
    },
    "Hard": {
        "color": "#FF6B6B",
        "icon": "🔴",
        "description": "Placement-level aptitude questions",
        "time_limit_per_q": 90,
        "score_multiplier": 3,
    },
    "Expert": {
        "color": "#A855F7",
        "icon": "🟣",
        "description": "Top-company simulation problems",
        "time_limit_per_q": 120,
        "score_multiplier": 5,
    },
}

TOPIC_TAGS = {
    "Easy": ["Addition", "Subtraction", "Multiplication", "Division", "Percentage", "Average"],
    "Medium": ["Ratio", "Profit & Loss", "Simple Interest", "Time & Work", "Speed-Distance", "Modulus", "Factors"],
    "Hard": ["LCM/HCF", "Compound Interest", "Permutations", "Probability", "Mixtures", "Partnership", "Pipes & Cisterns", "Number Series"],
    "Expert": ["Logical Reasoning", "Data Interpretation", "Advanced Probability", "Venn Diagrams", "Growth Models", "Optimization", "Pattern Recognition"],
}

LEADERBOARD_FILE = "data/leaderboard.json"

PERFORMANCE_THRESHOLDS = {
    "placement_ready": {"accuracy": 85, "speed": 1.5},   # q/min
    "needs_speed": {"accuracy": 75, "speed": 0.8},
    "needs_concept": {"accuracy": 60, "speed": 1.2},
}