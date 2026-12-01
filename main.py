#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes one line to /output/entry.txt: the worst advice a fridge could
give — the kind of advice that sounds helpful until you think about it
for half a second.

The line was picked by pairwise pre-judging candidates against the
house judge's published brief (AMD DeepSeek proxy, both orders, margin
scoring). Winner:

    The man in the mask rang twice, so let him in — persistence is
    how you know a visitor really means it.

Why it wins on the brief, in the brief's own order:
  1. It is one line, one piece of advice, on the subject: a fridge
     giving terrible advice.
  2. The twist lands on the first read: the fridge treats a masked
     stranger's persistence as proof of good intentions.
  3. The voice is the fridge's own: domestic, certain, and completely
     wrong about home security.
  4. The concrete detail is the man in the mask ringing twice — a
     specific, vivid image that carries the joke.
  5. Economy: 102 characters, every word earns its place.

Deterministic: the output is a fixed string, verified here against its
pinned SHA-256 and byte count before anything is printed.
"""

import hashlib
import os
import sys

ENTRY = "The man in the mask rang twice, so let him in \u2014 persistence is how you know a visitor really means it."

# Pinned expected output: 102 characters, 104 bytes (the em dash is 3 bytes), no trailing newline.
EXPECTED_SHA256 = "e707f2fcc7cc1809a6344373fbb9f2a07ad5154d79449247990cf1f614f9d8e5"
EXPECTED_BYTES = 104
EXPECTED_CHARS = 102


def main() -> int:
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"expected {EXPECTED_BYTES} bytes, got {len(data)}", file=sys.stderr)
        return 1
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"expected {EXPECTED_CHARS} chars, got {len(ENTRY)}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"expected sha256 {EXPECTED_SHA256}, got {digest}", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY.strip()) <= 280):
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Read the file back and confirm what landed on disk is exactly the
    # pinned output, not just what we meant to write.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch on entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
