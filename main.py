import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: AI stocks "
    "must deliver a future already in their price; Bitcoin only has to stay scarce."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
