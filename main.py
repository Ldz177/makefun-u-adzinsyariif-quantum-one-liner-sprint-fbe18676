"""Write the competition entry: one original one-liner spoken by a quantum computer.

Deterministic: no randomness, no time, no network, no reads outside the repo.
The entry is a single line, well under 280 characters.

The joke: a horoscope is unfalsifiable by design -- it can never be wrong.
For a quantum computer, that is literally true: the prediction "I'll meet
someone today and I won't" is not hedging, it is an accurate report. The
turn is the horoscope angle (fresh framing for superposition), not the cat,
not "two places at once", not "looking collapses it". Revised from v1 to
cut a redundant tail ("always right" ... "never wrong" said the same thing
twice); the payoff is now just "both come true".
"""

import os

JOKE = (
    "Being a quantum computer means my horoscope is always right: "
    "it says I'll meet someone today and I won't, and both come true."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
