import os

ENTRY = (
    "Bitcoin wins the next year, easily: AI stocks priced for "
    "perfection must deliver it; Bitcoin has no earnings to miss, "
    "just scarcity as money cheapens. Perfection breaks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
