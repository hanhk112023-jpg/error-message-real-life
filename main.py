#!/usr/bin/env python3
"""Funniest Error Message for Real Life: one sentence, <=180 chars,
at most 25 words.

HTTP 429 means "Too Many Requests", which maps deadpan-perfectly
onto emotional overload: the system is not broken, it is simply
rate-limiting you. The prescribed fix — wait, drink water, retry
being a person — is the standard human debugging procedure.
"""

import os
import sys

LINE = (
    "ERROR 429: Too many feelings requested; please wait 24 hours, "
    "drink water, and retry being a person."
)
LIMIT = 180  # the gate rejects anything longer
MAX_WORDS = 25  # ...and anything over 25 words


def main():
    line = " ".join(LINE.split())
    if len(line.split()) > MAX_WORDS:
        print(f"warning: line is {len(line.split())} words, over the "
              f"{MAX_WORDS}-word limit", file=sys.stderr)
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
