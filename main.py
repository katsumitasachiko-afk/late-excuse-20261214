"""Write a DIY delay whose final clause turns a draft repair into a new doorway.

Keep the consequence at the end: the 40-minute cutting job supplies both the
excuse and the punchline. The 128-character sentence plus LF stays below 156.
"""

import os
from pathlib import Path


ENTRY = (
    "I'm late because I used expanding foam to fix a draft by the front door "
    "and spent 40 minutes cutting myself a second front door."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Explicit bytes preserve the single LF and exact artifact size on every OS.
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
