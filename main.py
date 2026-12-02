import os

ENTRY_TEXT = "WARNING: Will say 'I'm five minutes away' from bed, in pajamas, with no intention of leaving."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
