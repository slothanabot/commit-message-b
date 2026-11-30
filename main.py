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

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    # Self-verify the gate limits before writing.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200 chars"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") <= 1, "entry must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and re-verify what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match expected text"
    assert 1 <= len(written) <= 200 and written.strip()
    print(f"wrote {OUTPUT_PATH} ({len(written)} chars, {len(encoded)} bytes)")


if __name__ == "__main__":
    main()
