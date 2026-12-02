"""Write the human warning label to /output/entry.txt."""

import os

ENTRY = "WARNING: Contains one human who wins every shower argument and goes blank when it counts."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
