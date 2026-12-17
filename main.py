#!/usr/bin/env python3
"""Gran's daily walk, honestly reported at last.

Revision: two trips while grandpa naps is the escalation.
"""

import os
from pathlib import Path

ENTRY = (
    "I told the doctor I walk daily. I do: fridge to biscuit tin, "
    "twice if your grandad's napping. Love, Gran x"
)
CAP = 120


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    assert "\n" not in text
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
