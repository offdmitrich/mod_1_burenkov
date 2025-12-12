from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Tuple

from utils import compute_distance, translate


DATA_FILE = Path("MyData")
SUPPORTED_LANGS = {"uk", "en"}


def load_data() -> Tuple[Tuple[float, float], Tuple[float, float], str]:
    """Try to load coordinates and language from data file."""
    with DATA_FILE.open("r", encoding="utf-8") as fh:
        raw = json.load(fh)
    ax, ay = raw.get("ax"), raw.get("ay")
    bx, by = raw.get("bx"), raw.get("by")
    lang = raw.get("lang", "uk")
    if not isinstance(ax, (int, float)) or not isinstance(ay, (int, float)):
        raise ValueError("Invalid A coordinates")
    if not isinstance(bx, (int, float)) or not isinstance(by, (int, float)):
        raise ValueError("Invalid B coordinates")
    if not isinstance(lang, str):
        raise ValueError("Invalid language")
    return (float(ax), float(ay)), (float(bx), float(by)), lang.lower()


def prompt_for_input() -> Dict[str, Any]:
    """Prompt the user for coordinates and language when data file is missing or bad."""
    ax, ay = map(float, input("Введіть координати точки A (x, y): ").split())
    bx, by = map(float, input("Введіть координати точки B (x, y): ").split())
    lang = input("Введіть мову інтерфейсу (uk/en): ").strip().lower()
    return {"ax": ax, "ay": ay, "bx": bx, "by": by, "lang": lang}


def save_data(data: Dict[str, Any]) -> None:
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    try:
        a, b, lang = load_data()
        read_ok = True
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        read_ok = False

    if not read_ok:
        data = prompt_for_input()
        save_data(data)
        print("Дані збережено в файл MyData")
        return

    # Fallback to Ukrainian if language is unsupported.
    lang = lang if lang in SUPPORTED_LANGS else "uk"

    print(f"{translate('language', lang)}: {translate(lang, lang)}")
    print(f"{translate('point_a', lang)}: {a[0]} {a[1]}")
    print(f"{translate('point_b', lang)}: {b[0]} {b[1]}")

    dist_a = compute_distance(a)
    dist_b = compute_distance(b)
    print(f"{translate('distance_a', lang)}: {dist_a:.3f}")
    print(f"{translate('distance_b', lang)}: {dist_b:.3f}")

    if dist_a > dist_b:
        print(translate("a_farther", lang))
    elif dist_b > dist_a:
        print(translate("b_farther", lang))
    else:
        print(translate("equal", lang))


if __name__ == "__main__":
    main()

