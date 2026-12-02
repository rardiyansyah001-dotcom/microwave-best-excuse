#!/usr/bin/env python3
"""The Microwave's Best Excuse — v2 (defrost angle).

Writes the microwave's one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset). One sentence, one
concrete image, first-person appliance voice, twist at the very end.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "I had it on defrost \u2014 I spent three minutes gently keeping "
    "your soup cold on purpose, and I regret nothing."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    text = EXCUSE.strip()
    if not text or text != text.strip():
        raise SystemExit("refusing to write blank or padded output")
    if "\n" in text or "\r" in text:
        raise SystemExit("refusing to write multi-line output")
    if sum(text.count(t) for t in ".!?") > 1:
        raise SystemExit("refusing to write more than one sentence")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"output length {len(text)} outside 1-280 chars")

    entry = output_dir / "entry.txt"
    entry.write_text(text + "\n", encoding="utf-8")
    # Grader reads the file as another user: readable, never touch /output itself.
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
