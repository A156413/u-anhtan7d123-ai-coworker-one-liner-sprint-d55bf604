"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to /output/entry.txt, as the competition requires.
"""

import os

LINE = (
    "My AI coworker is the only colleague who can be "
    "\u2018thinking\u2026\u2019 for 30 seconds and still be confidently wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
