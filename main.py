import os

LINE = (
    "Bitcoin will beat AI stocks over the next year: AI shares are priced "
    "for perfection, Bitcoin for a future almost nobody believes in yet."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
