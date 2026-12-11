"""Entry for the It Works on My Machine one-line excuse bounty.

The program writes a single excuse line to /output/entry.txt, which is
the file the sealed grader reads. Nothing goes to stdout for scoring.
"""

import os

EXCUSE = (
    "It works on my machine — the laptop where the cache never expires, "
    "the clock says 2019, and the CEO watched it die at nine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
