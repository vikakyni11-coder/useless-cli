"""Приветствия, прощания и ASCII-коробки."""

import random

GREETINGS = ["Привет", "Здравствуй", "Йо", "Салют", "Хеллоу", "Доброго"]
FAREWELLS = ["Пока", "До встречи", "Бывай", "До связи", "Всего доброго"]


def greeting(seed=None):
    """Случайное приветствие."""
    return random.Random(seed).choice(GREETINGS)


def farewell(seed=None):
    """Случайное прощание."""
    return random.Random(seed).choice(FAREWELLS)


def box(text, char="#"):
    """Обрамляет текст ASCII-рамкой."""
    width = len(text) + 4
    return "\n".join([char * width, f"{char} {text} {char}", char * width])
