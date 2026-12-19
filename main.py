"""The Pillow's Alibi: one funny line, spoken by the pillow in its own defence.

The pillow pleads its case in court: it was under the owner's head all
night, while the alarm clock did the whispering. Stdlib only, no network.
"""

import os

LINE = (
    "Your Honor, I was under his head all night; the alarm clock is the "
    "one who kept whispering 'five more minutes.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
