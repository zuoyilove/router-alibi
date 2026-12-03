#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty u-adzinsyariif-the-router-s-alibi-28df300e.

Writes one funny line, spoken in the voice of a home WiFi router, to
/output/entry.txt: its excuse for dropping the connection at exactly the
worst possible moment.

The line is fixed text, not generated: the program exists so the entry is a
runnable program (the harness runs main.py) and so the gate is enforced by
the program itself — it asserts the output is one line, UTF-8, non-blank,
and 1 to 140 characters, and prints the measured counts.
"""

import hashlib
import os
import sys

LINE = (
    "I dropped you the second your boss said 'you're hired'. "
    "The microwave and I share custody of 2.4GHz, and today was its weekend."
)

OUT = os.environ.get("ROUTER_ALIBI_OUT", "/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    # Gate, enforced here so the program fails loudly instead of shipping
    # an invalid entry: one line, UTF-8, not only whitespace, 1-140 chars.
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    chars = len(text)
    assert 1 <= chars <= 140, f"entry is {chars} characters, must be 1-140"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    # Read the file back and prove the bytes on disk are exactly the bytes
    # the gate approved: a silent short write must fail loudly, not ship.
    with open(OUT, "rb") as f:
        on_disk = f.read()
    assert on_disk == data, "round-trip mismatch: file on disk differs"
    digest = hashlib.md5(data).hexdigest()
    print(f"characters: {chars}")
    print(f"bytes: {len(data)}")
    print(f"md5: {digest}")
    print(f"wrote: {OUT}")
    print("round-trip: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
