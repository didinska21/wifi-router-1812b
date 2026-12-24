import os

LINE = "I dropped your mother's Sunday call again — grandchildren interrogation, 11th rescue this quarter. Keep telling her it's the signal. We're both lying now."
LIMIT = 160

assert len(LINE) <= LIMIT, f"line too long: {len(LINE)} > {LIMIT}"
assert "\n" not in LINE, "line must not contain a newline"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(len(LINE))
