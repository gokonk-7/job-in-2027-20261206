"""Your Job in 2027: The Sharpest Line.

Writes a single one-line prediction about AI and work in 2027 to
/output/entry.txt. The line is one sentence, 1-140 characters.
"""

import os

ENTRY = (
    "By 2027, the night guard's job is watching the AI watch the cameras "
    "\u2014 and taking the blame when it lets a raccoon in as staff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
