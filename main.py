#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Toddler's One-Line Negotiation'.

Writes one funny line, at most 120 characters, spoken by a toddler
negotiating with a parent, to entry.txt in the output directory.
"""
import os

LINE = "Deal: you eat my peas, I go straight to bed, and we both tell Dad I was very very brave."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
