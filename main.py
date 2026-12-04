"""Entry for the make.fun bounty: Wallet Horoscopes for Next Week.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "This week you'll sell the exact bottom, buy the exact top, and call both of them 'the plan.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
