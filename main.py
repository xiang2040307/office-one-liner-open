#!/usr/bin/env python3
"""The Office One-Liner Open — write one office joke to /output/entry.txt.

Joke (117 chars): the office plant outlasted every reorg, so HR promoted it.
Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not only
whitespace. The file is written with no trailing newline.
"""

import os
import stat

JOKE = (
    "Our office plant has survived three layoffs, two reorgs and one merger "
    "— so HR just promoted it to middle management."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    text = JOKE
    # Gate checks, done before writing anything.
    assert text.strip(), "entry must not be only whitespace"
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate allows 1-280"
    assert len(encoded) == len(text.encode("utf-8")), "must be valid UTF-8"
    # Subject check: the joke must be squarely about office life, so require
    # at least one office anchor word the judge's brief names.
    office_words = ("office", "meeting", "deadline", "colleague", "HR",
                    "reorg", "layoff", "manager", "sprint", "calendar")
    lowered = text.lower()
    assert any(w.lower() in lowered for w in office_words), \
        "entry must name something about office life"
    # One short joke, not a paragraph: cap at 40 words.
    assert len(text.split()) <= 40, "entry should stay a one-liner"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(encoded)
    os.chmod(OUT_PATH, 0o644)
    # Read-back verification: bytes on disk must equal what we wrote.
    with open(OUT_PATH, "rb") as f:
        on_disk = f.read()
    assert on_disk == encoded, "read-back mismatch"
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, f"output mode is {oct(mode)}, expected 0o644"
    print(f"wrote {len(text)} chars ({len(encoded)} bytes) to {OUT_PATH}")


if __name__ == "__main__":
    main()
