"""
Цифровая тень обобщённой системы поддержки геймификации обучения.
Модель учебная и имитационная; не является моделью конкретной LMS.
"""
from __future__ import annotations
import math
import random

BOUNDS = {
    "tasks": (1, 30),
    "points": (1, 100),
    "achievements": (1, 20),
    "difficulty": (1, 10),
    "initial_activity": (0, 100),
}

def simulate_system(parameters: dict, seed: int | None = None) -> dict:
    """Выполняет один виртуальный эксперимент и возвращает показатели системы."""
    for name, (low, high) in BOUNDS.items():
        if name not in parameters:
            raise ValueError(f"Отсутствует параметр: {name}")
        value = parameters[name]
        if not isinstance(value, (int, float)) or not low <= value <= high:
            raise ValueError(f"{name} должен находиться в диапазоне [{low}, {high}]")

    rng = random.Random(seed)
    tasks = float(parameters["tasks"])
    points = float(parameters["points"])
    achievements = float(parameters["achievements"])
    difficulty = float(parameters["difficulty"])
    activity = float(parameters["initial_activity"])

    # Эффект количества заданий: рост до умеренного значения, затем перегрузка.
    task_effect = 12 * math.exp(-((tasks - 12) / 11) ** 2) - max(0, tasks - 22) * 0.75
    # Сбалансированное начисление баллов предпочтительнее крайних значений.
    point_effect = 10 * math.exp(-((points - 45) / 35) ** 2) - max(0, points - 80) * 0.12
    achievement_effect = 8 * math.exp(-((achievements - 8) / 7) ** 2) - max(0, achievements - 15) * 0.5
    difficulty_penalty = 3.2 * abs(difficulty - 5.5) + max(0, difficulty - 7) * 2.0

    engagement = (
        0.48 * activity + 27 + task_effect + point_effect
        + achievement_effect - difficulty_penalty
        + rng.gauss(0, 2.2)
    )
    engagement = max(0.0, min(100.0, engagement))

    completion = (
        0.58 * engagement + 0.22 * activity + 18
        - 3.0 * max(0, difficulty - 5)
        - 0.7 * max(0, tasks - 20)
        + rng.gauss(0, 2.5)
    )
    completion = max(0.0, min(100.0, completion))

    effectiveness = (
        0.55 * engagement + 0.35 * completion
        + 0.10 * (100 - abs(points - 50) * 0.8)
        + rng.gauss(0, 1.8)
    )
    effectiveness = max(0.0, min(100.0, effectiveness))

    if engagement < 35 or completion < 30:
        status = "critical"
    elif engagement < 55 or completion < 50 or difficulty >= 9:
        status = "warning"
    else:
        status = "normal"

    return {
        "engagement": round(engagement, 3),
        "completion_rate": round(completion, 3),
        "effectiveness": round(effectiveness, 3),
        "status": status,
    }
