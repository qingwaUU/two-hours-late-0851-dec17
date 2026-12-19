"""Attempt 3 angle: a concrete physical mishap with a checkable consequence.

Earlier attempts showed that a specific, physical, slightly absurd mishap
lands better than an abstract one, so this entry escalates hiccups — a lane
no other title in the field was using — into a car alarm going off twice,
then closes on the writer already dressed and driving in.
"""

import os

ENTRY = (
    "Sorry, I woke up two hours late with hiccups violent enough to set "
    "off my car alarm twice. Dressed, still hiccuping, driving in now."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
