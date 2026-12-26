#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "In my defense, you only ever trusted me with polite drizzle, then "
    "expected promotion-level performance in sideways rain while "
    "sprinting to your 9am meeting."
)


def main() -> None:
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
