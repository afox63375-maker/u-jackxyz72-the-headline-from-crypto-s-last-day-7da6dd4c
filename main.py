#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (a single line, 1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output), then reads it
back and self-checks the gate: UTF-8, 1-200 characters, not whitespace
only, exactly one line, no trailing newline.

Python 3.13 standard library only.
"""

import os
import sys

HEADLINE = (
    "Bitcoin Crashes 15% to $45,500 on Crypto's Last Day as NSA Quantum "
    "Warning Liquidates $3.62 Billion; HODLers Learn the Dip Was a Cliff"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = HEADLINE
    if not text or not text.strip():
        print("error: headline is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: headline is {len(text)} chars, over the 200 cap",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: headline must be a single line", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Self-check: read the file back exactly as the gate will see it.
    with open(path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    assert decoded == text, "round-trip mismatch"
    assert 1 <= len(decoded) <= 200, "length out of range"
    assert decoded.strip(), "whitespace only"
    assert decoded == decoded.strip(), "leading/trailing whitespace"
    assert all(ord(c) < 128 for c in decoded), "non-ASCII character present"
    assert "\n" not in decoded and "\r" not in decoded, "not a single line"
    assert not raw.endswith(b"\n"), "trailing newline present"
    assert len(raw) == len(decoded), "multi-byte characters present"
    print(f"wrote {path}: {len(decoded)} chars, {len(raw)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
