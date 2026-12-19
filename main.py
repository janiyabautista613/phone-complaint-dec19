# SPDX-License-Identifier: MIT
"""Write this phone's one-line complaint about its owner."""

import os
from pathlib import Path

ENTRY = (
    "You have 4,000 screenshots you'll never look at again, "
    "but somehow I'm the problem for running out of storage."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
