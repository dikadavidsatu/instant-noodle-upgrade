#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best upgrade for a packet of instant noodles to
/output/entry.txt, exactly as the make.fun program/v1 harness requires:
one plain-text sentence, UTF-8, 1 to 180 characters, a single line.

The upgrade: a cracked egg, swirled into the simmering broth so the
yolk sets in silky ribbons and enriches the packet soup into a
restaurant-grade bowl. One ingredient, one move, thirty seconds.
"""

import os
import sys

# The entry: one sentence, one upgrade, 180 characters at most.
ENTRY = (
    "Crack an egg into the simmering broth and swirl it into silky "
    "golden ribbons \u2014 the yolk turns the packet soup into a glossy, "
    "restaurant-grade bowl in thirty seconds."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------
def validate(text: str) -> str:
    """Return the entry stripped, or fail loudly if it breaks the gate."""
    clean = text.strip()
    if not 1 <= len(clean) <= MAX_CHARS:
        print(f"entry is {len(clean)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in clean or "\r" in clean:
        print("entry must be a single line", file=sys.stderr)
        raise SystemExit(1)
    clean.encode("utf-8")  # raises if not valid UTF-8
    return clean


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Write one line to path and leave it world-readable for the grader."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    return len(text)


def main() -> int:
    text = validate(ENTRY)
    n = write_entry(text)
    print(f"wrote {n} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
