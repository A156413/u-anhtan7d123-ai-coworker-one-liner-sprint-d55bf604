"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to /output/entry.txt, as the competition requires.
"""

import os

# Competition gate: the one-liner must be at most 120 characters.
MAX_CHARS = 120

LINE = (
    "My AI coworker can say \u2018thinking\u2026\u2019 for 30 seconds, "
    "then deliver the wrong answer like it just won an award."
)


def main() -> None:
    # Fail loudly rather than submit an over-limit or multi-line entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
