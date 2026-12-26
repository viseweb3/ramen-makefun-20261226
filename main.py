"""One-line recipe for the perfect bowl of ramen.

Cookable as written: quantities for the broth base, a 10-minute
simmer, noodles cooked separately for 2 minutes so the broth stays
clear instead of gummy, and the toppings that finish it -- a jammy
6.5-minute egg, scallions, and chili crisp for heat.
"""

import os
from pathlib import Path

ENTRY = (
    "Simmer 3 cups chicken stock with ginger, garlic, 2 tbsp soy, "
    "1 tbsp mirin and sesame oil 10 minutes; add ramen cooked "
    "separately 2 minutes, a 6\u00bd-minute egg, scallions and "
    "chili crisp."
)
LIMIT = 200


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1  # one sentence, per the brief
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
