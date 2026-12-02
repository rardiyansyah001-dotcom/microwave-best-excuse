"""The Microwave's Best Excuse — make.fun program/v1 entry.

Writes one line to /output/entry.txt: the excuse the microwave offers
when the food comes out cold but the plate has been turning the whole
time. Deterministic, no network, no randomness.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "I spun your soup for three minutes straight, so if it's still cold, "
    "take it up with the heating department \u2014 I only do rotations."
)

MAX_CHARS = 280


def entry_text() -> str:
    """Return the single excuse line, validated against the gate."""
    line = " ".join(EXCUSE.split())
    if not line:
        raise ValueError("excuse line is empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("excuse must be a single line")
    # One sentence only: the judge scores a single line, so a second
    # sentence terminator before the final character is a defect.
    if any(ch in line[:-1] for ch in ".!?"):
        raise ValueError("excuse must be a single sentence")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the 280 limit")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry_text() + "\n", encoding="utf-8")
    # The grader collects outputs as another user: leave the file
    # world-readable (0644). Never chmod the /output directory itself.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
