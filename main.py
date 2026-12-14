"""One-line late excuse entry: the goose incident.

Writes a single sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). The sentence is
kept well inside the 1-160 character gate.
"""

import os
from pathlib import Path

LINE = (
    "A goose stole my car keys, honked once like it was the victim, "
    "and only traded them back for my breakfast sandwich."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
