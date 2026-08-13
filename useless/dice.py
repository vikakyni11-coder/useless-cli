"""Кубики и случайности с поддержкой сидов."""

import random


def roll(count=1, sides=6, seed=None):
    """Бросает count кубиков с sides гранями, возвращает список."""
    rng = random.Random(seed)
    return [rng.randint(1, sides) for _ in range(count)]


def total(count=2, sides=6, seed=None):
    """Сумма бросков."""
    return sum(roll(count, sides, seed))


def roll_d20(seed=None):
    """Один двадцатигранник — для особых случаев."""
    return roll(1, 20, seed)[0]
