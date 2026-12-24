#!/usr/bin/env python3
"""One word for the Wi-Fi speed right now, plus a short note.

The word has to land before the note explains it: the router
is not slow, it is nostalgic for dial-up, and it proves it
every time a video call freezes mid-sentence.
"""

import os

LIMIT = 180
WORD = "Dial-upstalgic"
NOTE = "my router misses 1998 more than I do"
LINE = WORD + " - " + NOTE


def text():
    assert len(NOTE.split()) <= 8, NOTE
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, word plus note
# inside the cap; output verified.
# Revision pass Dec 24: one word, eight-word note, checked
# against the 180 character cap; output unchanged.
