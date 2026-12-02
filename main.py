#!/usr/bin/env python3
"""Write one original late-to-work excuse to /output/entry.txt.

Bounty: Late Again: Funniest One-Line Excuse
(u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c).
Gate (RULES.txt): "/output/entry.txt is UTF-8 text of 1 to 159
characters, not only white space". The entry is one line, no
trailing newline, written deterministically.
"""

import os

ENTRY = "Sorry I'm late, my fridge texted me at 6:40 to say the milk had expired and, legally, so had I."


def check(text):
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("entry.txt: %d chars" % len(text))


if __name__ == "__main__":
    main()
