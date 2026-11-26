#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Excuse for Skipping a Meeting".

Writes one razor-sharp excuse line to /output/entry.txt and verifies the
competition gate: 1-200 characters, exactly one line, no leading/trailing
whitespace, no trailing newline, valid UTF-8.
"""

import os

# The excuse itself: 126 characters, safely inside the 1-200 gate, with the
# em-dash doing the comic timing (a pause before the calendar's betrayal).
ENTRY = (
    "Sorry, I can't make it \u2014 my calendar already declined this meeting "
    "on my behalf. It knows me better than I do, and it's right."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry before writing.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "entry must be exactly one line: a newline would split the excuse "
        "and fail the competition gate"
    )
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Re-read from disk and verify it matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, "file on disk does not match the entry"
    assert 1 <= len(on_disk) <= 200
    assert "\n" not in on_disk and "\r" not in on_disk
    assert on_disk == on_disk.strip()

    print(f"OK: wrote {len(on_disk)} characters to {OUTPUT_PATH}")
    print(on_disk)


if __name__ == "__main__":
    main()
