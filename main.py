#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes one text message to <output>/entry.txt: a mom who has just
learned to text, an accidental close-up of her thumb sent to the
family chat, fourteen hearts, and the proud sign-off every real
mom adds even though her name is already on the message. Specific,
visual and warm, inside the gate's 120 characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "I sent the family chat a close-up of my thumb by accident "
    "and it got 14 hearts. Your mother is an influencer now. -Mom"
)


MAX_CHARS = 120  # the gate's limit for this bounty


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
