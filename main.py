#!/usr/bin/env python3
"""Your Fridge's Worst Advice -- make.fun entry.

Writes one line of terrible advice that a smart home device gives its
owner to /output/entry.txt: the doorbell, honestly trying to help, tells
its owner to let the masked man in, because ringing twice proves he really
means it.

The entry is deterministic: the program always writes the same line, and
it checks that line against its pinned SHA-256 hash and exact byte count
before it writes anything, so a changed line can never slip through
unnoticed. Standard library only; no network, no randomness, no arguments.
"""

import hashlib
import os
import sys

LINE = (
    "The man in the mask rang twice, so let him in \u2014 persistence is "
    "how you know a visitor really means it."
)

# Pinned identity of the exact bytes written to /output/entry.txt.
EXPECTED_SHA256 = "e707f2fcc7cc1809a6344373fbb9f2a07ad5154d79449247990cf1f614f9d8e5"
EXPECTED_BYTES = 104
EXPECTED_CHARS = 102

# The gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def build_entry_bytes():
    """Return the entry text as UTF-8 bytes, after the pinned checks."""
    text = LINE
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, outside the gate "
            f"{GATE_MIN_CHARS}..{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only white space")
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 {digest} != {EXPECTED_SHA256}")
    return data


def main():
    data = build_entry_bytes()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never remove the output directory: the grader mounts it, so only
    # create it when it is missing and write the file inside it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
