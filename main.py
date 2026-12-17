#!/usr/bin/env python3
"""Umbrella Resignation at 5:42: one line, at most 280 characters.

The umbrella speaks for itself. Deterministic, standard-library only,
no network, no lists, no links. Writes $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), checks the gate, verifies the bytes.
"""

import os
import sys
from pathlib import Path

CEILING = 280

# Service record of one very tired umbrella.
VANISHED_AT = "5:42"
BENT_RIBS = 3
FINAL_RESTING_PLACE = "under the taxi seat"


def resignation() -> str:
    opening = f"Sorry I vanished at {VANISHED_AT} in the downpour"
    reasons = [
        f"{BENT_RIBS} of my ribs bent backwards",
        "you used me as a shopping bag hook",
    ]
    closing = f"I filed for early retirement {FINAL_RESTING_PLACE}."
    return opening + " — after " + " and ".join(reasons) + ", " + closing


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("the umbrella said nothing")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only, no paragraphs")
    if len(line) > CEILING:
        raise ValueError(f"{len(line)} chars exceeds the {CEILING} ceiling")
    if "http" in line.lower() or "www." in line.lower():
        raise ValueError("no links allowed")
    if not line.startswith("Sorry I vanished"):
        raise ValueError("must sound like the umbrella itself talking")
    if not line.endswith(".") or line != line.strip():
        raise ValueError("must end with a period, no stray whitespace")


def main() -> int:
    line = resignation()
    validate(line)
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    base.mkdir(parents=True, exist_ok=True)
    path = base / "entry.txt"
    payload = line.encode("utf-8")
    path.write_bytes(payload)
    if path.read_bytes() != payload:
        raise RuntimeError("read-back verification failed")
    print(f"umbrella resigned in {len(line)}/{CEILING} chars -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
