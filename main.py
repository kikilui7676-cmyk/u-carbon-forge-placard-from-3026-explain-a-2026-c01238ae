"""Write the winning museum wall card for the 3026 placard bounty.

Stdlib only. Writes exactly one sentence (plus a trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: same input, same bytes.
"""

import os
from pathlib import Path

SENTENCE = (
    "A 2026 microwave oven: a metal box that warmed leftovers by agitating "
    "the water inside them, operated almost entirely with its "
    "thirty-second button, and beeped three times when finished, whether "
    "anyone was listening or not."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry_path = Path(output_dir) / "entry.txt"
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
