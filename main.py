import os

LINE = (
    "Bitcoin wins the year, and it isn't close: AI stocks must deliver the "
    "perfection already priced in; Bitcoin has no earnings to miss, just "
    "scarcity as money cheapens."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
