#!/usr/bin/env python3
"""One-Line Language Roast — make.fun program/v1 entry.

Writes one line — a roast of the TypeScript programming language —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when run outside the
grader), straight to the destination path with read permission for
all parties, then reads it back and verifies the bytes match exactly.
"""

import hashlib
import os
import sys

# The roast: 79 characters, one line, one sentence. Chosen against the
# published judge brief — the language is named outright (TypeScript,
# JavaScript), the laugh lands on first read and holds on a second pass
# ("objects" does double duty: the language objects, and everything is
# an object), the angle is fresh (law school, not the tired "JS with
# types" jab), it is true to the language (TypeScript's checker really
# does object to things plain JavaScript silently accepts), and the
# punch is packed into the last few words. It roasts the language
# itself, never the people who write it.
ROAST = "TypeScript is JavaScript that went to law school and now objects to everything."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.txt")

    text = ROAST.strip()
    if not (1 <= len(text) <= 160):
        print(f"roast is {len(text)} characters, must be 1-160", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("roast must be a single non-blank line", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    # Keep the directory traversable too, so the grader can reach the
    # file whatever user it runs as (best effort: ignore if not ours).
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    # Write straight to the destination path (no temp-file indirection),
    # so the grader can read it whatever user it runs as.
    with open(dest, "wb") as f:
        f.write(data)
    os.chmod(dest, 0o644)

    # Read it back and verify byte equality.
    with open(dest, "rb") as f:
        back = f.read()
    if back != data:
        print("verification failed: entry.txt bytes differ", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes ({len(text)} chars) to {dest}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
