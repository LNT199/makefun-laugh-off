"""Writes the one-line laugh-off entry to /output/entry.txt and prints it."""

import os

ENTRY = "My washing machine ate one sock and left a ransom note written in lint."

# One line, one joke: the machine is the culprit and the lint is the evidence.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
