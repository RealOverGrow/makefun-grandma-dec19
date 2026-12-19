#!/usr/bin/env python3
"""Grandma's funniest one-liner: canonical grievance (family only calls
when the Wi-Fi dies), specific food count, ends on an action she took.
Gate: single line, at most 120 characters, written to entry.txt.
Delivery (Lesson 41): the file under $OUTPUT_DIR (default /output) is
the entry; printing alone would never be judged.
"""
import os

LINE = (
    "Nobody calls unless the Wi-Fi dies, so I unplugged it, "
    "baked 40 meatballs, and charged your cousins admission."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"gate: {len(LINE)} chars, max 120"
    assert "\n" not in LINE, "gate: must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
