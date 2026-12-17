"""Cat's Out-of-Office: one-line auto-reply written by the cat.

The joke mechanism: the cat sat on the incoming email because it was
warm, so the email (and the sender's deadline) now belong to the cat
until the owner -- reduced to "the can-opener" -- returns.
"""

import os

PARTS = [
    "Auto-reply: my human is on vacation.",
    "I read your email, sat on it because it was warm,",
    "and it is mine now \u2014 your deadline too \u2014",
    "until the can-opener returns.",
]

LINE = " ".join(PARTS)
assert 1 <= len(LINE) <= 200, f"line must be 1..200 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
