"""Best Excuse Wins — one-line deadline excuse writer.

The line is a hyper-specific, obviously-invented disaster: the laptop dies
one minute before the deadline, and the repair guy's verdict ("I've never
seen one this dead") turns a dead machine into a deadpan punchline. Specific
voice and detail, a sharp turn, sayable out loud, and tight at 102 chars.
"""

import os

MAX_CHARS = 140

ENTRY = "The deadline was 5pm, my laptop died at 4:59, and the repair guy said 'I've never seen one this dead'."

assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the 1-140 char gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
