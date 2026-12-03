"""Write the human warning label to /output/entry.txt."""

import os

ENTRY = 'WARNING: This human says "on my way" from the sofa, then gets ready as if the lie created urgency.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
