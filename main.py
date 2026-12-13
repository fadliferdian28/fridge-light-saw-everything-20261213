#!/usr/bin/env python3
"""Print the fridge light's one-line testimony for make.fun."""

import os
from pathlib import Path

LINE = (
    "I watched him eat his sister's tiramisu with a soup spoon at 3 a.m., "
    "whispering 'it expires tomorrow.' The dog confesses at breakfast; "
    "I lit the rehearsal."
)


def main() -> None:
    # The gate allows at most 160 characters on exactly one line.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
