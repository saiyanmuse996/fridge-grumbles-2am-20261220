"""The fridge at 2 AM: one complaint, written verbatim for the judge.

The voice is the appliance itself, cold and put upon, counting what it
keeps in the dark: leftovers, secrets, and one yogurt abandoned since
March. The grudge has had months to ripen, so the punchline lands as a
custody claim rather than another snack or diet joke.
"""

import os

# 117 of the 139 characters the gate allows; one line, no second line.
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
