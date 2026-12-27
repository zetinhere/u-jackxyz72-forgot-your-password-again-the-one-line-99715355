"""Forgot Your Password Again: The One-Line Excuse (make.fun).

Writes one funny excuse, at most 140 characters, to /output/entry.txt.

Candidates considered and rejected:
- the 'incorrect' password gag (a classic, so likely duplicated);
- a wedding-anniversary line (funny, but the couch tag explained
  the joke after it had landed);
- a childhood-street line (neat, but no specific person in it).

The chosen line instead stacks three believable details -- the 2am
change, an ex who knew the cat-and-year password, and a reset link
sent to a second locked inbox -- so the excuse escalates inside one
sentence and the punchline is the loop it traps the speaker in.
"""

import os

# Revision: tightened the ending so the last word carries the turn --
# the rescue route is locked "too" -- and dropped the filler "also".
LINE = (
    "I changed it at 2am after my ex guessed Biscuit2019; "
    "now the reset link goes to an inbox I'm locked out of too."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """The gate: UTF-8 text, 1-140 chars, not only whitespace, one line."""
    text = text.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")
    return text


def write_entry(path: str = OUTPUT_PATH) -> str:
    text = validate(LINE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return text


if __name__ == "__main__":
    write_entry()
