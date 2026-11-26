"""One-star review of the Moon for make.fun.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, standard library only, fully deterministic.
"""

import os
from pathlib import Path

# The entry: one line, one-star review of the Moon.
ENTRY = (
    "One star. Controls my tides, wrecks my sleep, and after "
    "4 billion years still won't show me its other side."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
