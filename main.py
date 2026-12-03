#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — writes the entry joke to entry.txt.

The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space, a single line.
"""
import os

ENTRY = "My manager called a quick sync to cut meeting time; 45 minutes later, the only motion carried was the coffee machine's request for a raise."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
