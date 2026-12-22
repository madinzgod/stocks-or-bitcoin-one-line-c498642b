import os

LINE = (
    "Bitcoin wins the year, and it isn't close: AI stocks must deliver "
    "perfection already paid for; Bitcoin merely stays scarce as money "
    "cheapens. Perfection breaks. Scarcity doesn't."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
