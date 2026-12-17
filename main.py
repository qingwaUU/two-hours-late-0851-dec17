"""Two Hours Late, One Perfect Excuse — one text to the boss."""

import os

LINE = "Sorry, just woke up two hours late; my body filed for overtime. I'll skip lunch, stay late, and catch up today."

assert len(LINE.split()) < 25, len(LINE.split())
assert len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(f"words={len(LINE.split())} chars={len(LINE)}")
