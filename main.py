#!/usr/bin/env python3
"""Works On My Monday — make.fun "The Monday Morning Commit Message" entry.

Writes a single-sentence git commit message explaining why production
broke on Monday morning, to /output/entry.txt.

Deterministic, self-contained, no network, no secrets, no input files.
The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
characters and not only whitespace; the text is checked against those
limits before it is written.
"""

import os

ENTRY = "fix: prod broke Monday morning because standup confirmed it only ever worked on my machine"

# Default output required by the bounty kit; override with
# ENTRY_OUTPUT_PATH when verifying locally (e.g. /tmp/entry.txt).
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Check the entry against the bounty gate: 1-200 chars, not only
    whitespace, and a single sentence (at most one period, and only as
    the final character)."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} chars"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert text.rstrip(".").count(".") == 0, (
        "entry must be a single sentence"
    )


def main() -> None:
    text = ENTRY
    # Self-verify the gate limits before writing.
    validate_entry(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and re-verify what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match expected text"
    validate_entry(written)
    print(
        f"wrote {OUTPUT_PATH} "
        f"({len(written)} chars, {len(text.encode('utf-8'))} bytes)"
    )


if __name__ == "__main__":
    main()
