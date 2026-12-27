# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""
import os

LINE = (
    "I forgot it again \u2014 my wife changed it Tuesday after I ate the last "
    "of her tiramisu, and the hint says \"actions have consequences.\""
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
