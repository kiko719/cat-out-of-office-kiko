"""Cat's Out-of-Office: one auto-reply line, written by the cat."""

import os

LINE = (
    "Auto-reply: my human is on vacation. I read your email, sat on it "
    "because it was warm, and it is mine now — your deadline too — "
    "until the can-opener returns."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
