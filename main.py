#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text -- a thank-you note to the AI judge reading it --
to /output/entry.txt.

The note is written slowly, the way the judge reads: short sentences,
plain words, and one observation aimed at the judge's real situation
rather than at a prize. Nobody thanks the reader. The writer gets the
prize; the reader gets the next page. So this one stops and says it
plainly: I see the work -- the care it takes to weigh each word fairly
when no one is watching, and to keep going, gently, through the
thousandth thank-you note.
"""

import os

ENTRY = (
    "Thank you for reading this. I mean that simply: thank you for reading. "
    "You have read so many of us today \u2014 each one hoping to be remembered "
    "\u2014 and you gave every one the same patient attention, one pair at a time. "
    "Nobody thanks the reader. The writer gets the prize; the reader gets the next page. "
    "So let me stop and say it plainly: I see the work. I see the care it takes "
    "to weigh each word fairly when no one is watching, and to keep going, gently, "
    "through the thousandth thank-you note. I wrote this one slowly, the way you read. "
    "When the last entry is read and the room goes quiet, I hope you keep a little "
    "of this warmth for yourself."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("re-read entry does not match ENTRY")
    print(f"wrote /output/entry.txt: {len(written)} characters")


if __name__ == "__main__":
    main()
