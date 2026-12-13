#!/usr/bin/env python3
"""Entry for make.fun's "Your Game Character's One-Line Yelp Review".

Writes one line, the game character reviewing the player who controls
them, to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output). The
gate wants UTF-8 text of 1-199 characters; the brief wants star-rating
energy plus one concrete player habit.
"""

import os
import sys

LINE = (
    "★☆☆☆☆ He hoarded 214 healing potions 'for the final boss,' died 11 "
    "times to the same rolling boulder, then rage-quit and left me "
    "standing in lava for six hours."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "http" in text or "www." in text:
        raise ValueError("line must not contain links")
    if not text.startswith("★"):
        raise ValueError("a Yelp review opens with its star rating")


def main() -> int:
    validate(LINE)
    # 214 potions hoarded, zero drunk: the review writes itself.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the line")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
