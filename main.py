"""One excuse, written where the grader looks for it.

Bounty: It Works on My Machine: One Line Excuse.
The sealed interface reads /output/entry.txt and nothing else, so this
script drops the excuse there, exactly as the demo died: in front of
the CEO, at nine, with the clock insisting it is 2019.
"""

import os

MACHINE = "the laptop where the cache never expires"
CLOCK = "the clock says 2019"
WITNESS = "the CEO watched it die at nine"


def excuse() -> str:
    return f"It works on my machine — {MACHINE}, {CLOCK}, and {WITNESS}."


def drop_line() -> None:
    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
    try:
        os.write(fd, excuse().encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    drop_line()
