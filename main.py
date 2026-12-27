# SPDX-License-Identifier: MIT
"""A smoke detector reviews dinner: one star, no survivors among the courses."""
import os

LINE = (
    "One star. The salmon arrived as charcoal with ambitions, the garlic "
    "bread set off my solo, and dessert was the owner fanning me with a tea towel."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
