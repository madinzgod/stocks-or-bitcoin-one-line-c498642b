import os

LINE = (
    "Bitcoin wins the next year: AI stocks must deliver the future already "
    "in their price; Bitcoin only has to stay scarce while money gets cheaper."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
