import os

LINE = "Sorry, I dropped your mother's call — she only rings on Sundays to ask about grandchildren, and I've quietly rescued you eleven times. You're welcome."
LIMIT = 160

assert len(LINE) <= LIMIT, f"line too long: {len(LINE)} > {LIMIT}"
assert "\n" not in LINE, "line must not contain a newline"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(len(LINE))
