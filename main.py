#!/usr/bin/env python3
"""Tape in My Hair, Present Included.

One text to the boss after waking up two hours late, filed a week
before Christmas.

The excuse is a fight the sender lost the night before. They stayed
up wrapping the boss's Christmas present -- the one present that
cannot be wrapped badly, because the recipient signs off on leave
requests -- and gift wrap, as anyone who has met it at midnight
knows, does not lose quietly. Corners fold wrong. Tape sticks to
itself, to the scissors, to sleeves, and finally to hair. The
present got wrapped. The wrapper did not get to bed.

So the text opens with the evidence still attached: tape in the
hair. That detail does the work an apology cannot. It proves the
story, it is faintly ridiculous, and it is exactly the kind of
thing a person blurts out before they have had time to compose a
better excuse. No alarm failed, no dream shift was worked, no body
filed paperwork. There is just a person, two hours late, wearing
the packaging.

Then the close turns the excuse into a transaction: leaving now,
present included. The boss is not only being told why their worker
is late; they are being reminded that the lateness was, in a small
and tape-covered way, for them. It is hard to stay furious at a
present that is already on its way.

Formally, the entry obeys the brief: one text message to the boss
after waking up two hours late, at most twenty-five words (this
one uses twenty-three, so it also satisfies an under-twenty-five
reading), at most one hundred and eighty characters. The
validation below enforces those limits so the text cannot drift
out of spec if it is edited later.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one
text, tape and all.
"""

import os

# The entry itself: evidence first, bribe last.
ENTRY = (
    "Sorry boss, just woke up two hours late, tape still in my "
    "hair: wrapping your Christmas present beat me. Leaving now, "
    "present included."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(entry):
    """Check that the entry satisfies the late-for-work brief.

    The entry must be non-empty, at most one hundred and eighty
    characters, at most twenty-five words by whitespace split, and
    contained on a single line with no surrounding whitespace, the
    way a real text message arrives. Returns the entry unchanged
    when every check passes; raises AssertionError with a clear
    message when any check fails.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be between 1 and {MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    words = entry.split()
    assert 1 <= len(words) <= MAX_WORDS, (
        f"entry must be between 1 and {MAX_WORDS} words, "
        f"got {len(words)}"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    directory = output_dir()
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
