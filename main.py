import os

ENTRY = (
    "Bitcoin wins the year, and not close: AI stocks must deliver "
    "perfection already paid for, while scarce Bitcoin rides cheaper "
    "money. Perfection breaks; scarcity compounds."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
