"""What Your Phone Battery Really Thinks of You Wins — make.fun entry.

Writes one line, 25 words or fewer, in the voice of a phone battery down
to its last 3% charge, to /output/entry.txt.
"""

import os

LINE = (
    "I'm at 3% because you used my flashlight "
    "to find the charger you were sitting on."
)


def main() -> None:
    # Gate: 1-200 UTF-8 characters; task: 25 words or fewer.
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
