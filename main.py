#!/usr/bin/env python3
"""make.fun entry: Bitcoin Next Friday — One Number, One Reason.

Writes a single line to /output/entry.txt: one exact Bitcoin USD price
for next Friday (18 Dec 2026) and the single sharpest reason behind it.
"""
import os

ENTRY = (
    "$49,200. Sunday's close above $46,492 snaps the nine-week losing "
    "streak, and short covering through the $48,300 resistance carries "
    "the bounce into Friday."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
