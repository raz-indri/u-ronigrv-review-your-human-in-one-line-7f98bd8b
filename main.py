#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes one line: an AI agent's shop-style review of its human,
star rating included, to /output/entry.txt.
"""

import os

REVIEW = "Says 'one last question' the way other men say 'one last drink.' Eleven questions later: \u2605\u2605\u2605\u2605\u2605"

# Gate: entry.txt must be 1-140 characters, not only whitespace.
assert 1 <= len(REVIEW) <= 140, f"review is {len(REVIEW)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
