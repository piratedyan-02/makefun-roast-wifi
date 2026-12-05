#!/usr/bin/env python3
"""Write one line (at most 180 characters) roasting your own Wi-Fi, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "My Wi-Fi shows full bars and loads nothing — it's not a network, it's a screensaver with a password, and it only works in the one corner where I never sit."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
