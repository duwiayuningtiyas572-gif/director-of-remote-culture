#!/usr/bin/env python3
"""Director of Remote Culture"""

import os
from pathlib import Path

ENTRY = (
    "At 8:12 my boss made me stand for the quarterly review; by 8:13 my duck "
    "pajamas were 'team culture,' 14 coworkers copied them by Friday, and now "
    "I'm management."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
