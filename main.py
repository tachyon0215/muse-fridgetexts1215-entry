#!/usr/bin/env python3
"""The Fridge Texts at 3AM - make.fun entry. Stdlib only, deterministic."""
import os
from pathlib import Path

TEXT = "It's 3 a.m. You've opened me four times tonight hoping better food moved in. It hasn't. Close the door and go to bed."

def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 160:
        raise ValueError("entry must be 160 characters or fewer")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "3 a.m." not in text:
        raise ValueError("entry must be a 3 a.m. text")

def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
