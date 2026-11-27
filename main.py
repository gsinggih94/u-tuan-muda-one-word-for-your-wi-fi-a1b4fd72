"""One Word for Your Wi-Fi — entry program.

Writes the entry's single word to /output/entry.txt, the file the
make.fun gate reads (UTF-8 text, 1-20 characters, not only whitespace).

The word: "Diva".

Why this word: home Wi-Fi behaves like a diva. It is flawless while
nothing matters, then throws a tantrum the second an important call
starts; it demands perfect conditions and perfect attention, and it
only performs on its own terms. That is funny at once, true to how
home Wi-Fi actually behaves, and a fresh angle on a familiar
annoyance — not another "slow" or "buffering". It also works as a
network name, which is what the winning word becomes.
"""

import os

WORD = "Diva"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the gate ourselves before writing: one word, 1-20 chars,
    # not only white space, so a bad word can never reach the judge.
    if not (1 <= len(WORD) <= 20) or not WORD.strip() or len(WORD.split()) != 1:
        raise ValueError(f"entry word fails the gate: {WORD!r}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
