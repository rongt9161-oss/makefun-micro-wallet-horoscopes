import os

# Entry for make.fun: Wallet Horoscopes for Next Week.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "This week you'll sell the exact bottom, buy the exact top, and call both of them 'the plan.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
