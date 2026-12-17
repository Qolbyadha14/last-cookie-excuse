"""Last Cookie Excuse: A One-Line Comedy Bout -- v1.

Writes ONE funny line (1-120 characters) to /output/entry.txt:
an excuse for eating the last Christmas cookie.

Why this line, against the judge's criteria in order:
1. Excuse first: it names the last Christmas cookie and gives a
   reason it had to be eaten -- it already carried the eater's
   name in icing and a bite was already missing.
2. Funny on first read through a surprising turn: the eater is
   not confessing, they are destroying evidence before the one
   witness, Grandma, can testify.
3. Original: no Santa, reindeer, elf or cheap cookie pun, which
   the judge brief says it has a low tolerance for; a named
   cookie, a missing bite and a witness are concrete detail.
4. Short and well timed: two beats, setup then punchline in the
   final clause, nothing spare at 116 of 120 characters.
5. Family-friendly plain English, no brand names, no links.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "The last Christmas cookie had my name in icing and a bite "
    "missing. I finished the evidence before Grandma testified."
)

MIN_CHARS = 1
MAX_CHARS = 120
REQUIRED = (
    "last Christmas cookie",
    "my name in icing",
    "a bite missing",
    "finished the evidence",
    "Grandma testified",
)


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text:
        raise ValueError("entry must be one line")
    for fragment in REQUIRED:
        if fragment not in text:
            raise ValueError(f"entry must include {fragment!r}")
    # Setup before punchline: the named, bitten cookie first,
    # the evidence twist in the final clause.
    order = [text.index(fragment) for fragment in REQUIRED]
    if order != sorted(order):
        raise ValueError("setup must land before the punchline")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    if not text.endswith("."):
        raise ValueError("entry should land, not trail off")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
