#!/usr/bin/env python3
"""One Line: The Fridge at Midnight - make.fun bounty entry.

Writes the one-sentence line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output), per the kit contract.
"""

import os

LINE = (
    "Opening the fridge at midnight is just hitting refresh in person: "
    "nothing new has arrived since dinner, but I check again in case "
    "the cheese has replied."
)


def main() -> None:
    # Gate guard: the scorer accepts 1..280 characters of UTF-8 text.
    # Fail loudly here rather than ever write an invalid entry.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, cap is 280"
    assert LINE.strip() == LINE and LINE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
