"""The fridge at 2 AM: one complaint, written verbatim for the judge."""

import os

ENTRY = "It's 2 AM. I keep your leftovers, your secrets, and a yogurt from March that I'm now legally raising as my own child."

assert 1 <= len(ENTRY) <= 139, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
