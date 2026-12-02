#!/usr/bin/env python3
"""Write one original late-to-work excuse to entry.txt.

Bounty: Late Again: Funniest One-Line Excuse
(u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c).
Gate (RULES.txt): "/output/entry.txt is UTF-8 text of 1 to 159
characters, not only white space". The entry is one line, no
trailing newline, written deterministically.
"""

import os

# --- Entry ---------------------------------------------------------------
ENTRY = "Sorry I'm late, my fridge texted me at 6:40 to say the milk had expired and, legally, so had I."

# --- Limits (from RULES.txt gate) ----------------------------------------
MIN_CHARS = 1
MAX_CHARS = 159

# --- Output --------------------------------------------------------------
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


# --- Checks --------------------------------------------------------------
def check(text):
    """Enforce the sealed-scorer gate on the entry text."""
    assert text.strip(), "entry must not be only white space"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, "entry must be 1-159 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    return text


# --- Validation --------------------------------------------------------
def validate(text, out_dir):
    """Validate entry and output dir together before writing anything.

    Returns the absolute path of the entry file. Raises on any failure
    so a bad entry or an unwritable directory never produces a
    half-written entry.txt.
    """
    text = check(text)
    if not out_dir or not out_dir.strip():
        raise ValueError("output directory must not be empty")
    out_dir = os.path.abspath(out_dir)
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise ValueError("output path exists and is not a directory: %s" % out_dir)
    return text, os.path.join(out_dir, OUTPUT_FILENAME)


# --- Main ----------------------------------------------------------------
def main():
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    text, path = validate(ENTRY, raw_dir)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("entry.txt: %d chars" % len(text))


if __name__ == "__main__":
    main()
