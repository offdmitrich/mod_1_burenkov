import math
from typing import Iterable, Tuple


def compute_distance(point: Tuple[float, float]) -> float:
    """Return distance from origin for a 2D point."""
    x, y = point
    return math.hypot(x, y)


def translate(key: str, lang: str = "uk") -> str:
    """Simple translation helper with Ukrainian fallback."""
    translations = {
        "language": {"uk": "Мова", "en": "Language"},
        "uk": {"uk": "Українська", "en": "Ukrainian"},
        "en": {"uk": "Англійська", "en": "English"},
        "point_a": {"uk": "Координати точки A (x, y)", "en": "Point A (x, y)"},
        "point_b": {"uk": "Координати точки B (x, y)", "en": "Point B (x, y)"},
        "distance_a": {"uk": "Відстань до точки A", "en": "Distance to point A"},
        "distance_b": {"uk": "Відстань до точки B", "en": "Distance to point B"},
        "a_farther": {"uk": "Відстань до точки A більша!", "en": "Point A is farther!"},
        "b_farther": {"uk": "Відстань до точки B більша!", "en": "Point B is farther!"},
        "equal": {"uk": "Відстані рівні!", "en": "Distances are equal!"},
    }
    lang = lang if lang in ("uk", "en") else "uk"
    return translations.get(key, {}).get(lang, key)

