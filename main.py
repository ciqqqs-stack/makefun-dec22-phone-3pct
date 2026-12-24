#!/usr/bin/env python3
"""Entry: writes entry.txt for the grader."""
import os
from pathlib import Path
ENTRY = 'At 3%, tell Siri I always loved her, tell Maps I faked those shortcuts, and plug me in, coward.'
def main():
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
if __name__ == "__main__":
    main()
