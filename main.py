#!/usr/bin/env python3
"""Your Phone at 3%: writes the one-line entry for the grader."""
import os
from pathlib import Path

ENTRY = "At 3%, tell Siri I always loved her, tell Maps I faked those shortcuts, and plug me in, coward."
LIMIT = 140


def validate(text):
    assert text.strip(), "entry is empty"
    assert "\n" not in text.strip(), "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, over {LIMIT}"
    assert "3%" in text, "entry must mention the 3% battery"
    return text


def main():
    line = validate(ENTRY)
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} / {LIMIT} characters)")


if __name__ == "__main__":
    main()
