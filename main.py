"""Write the human warning label to /output/entry.txt."""

import os

ENTRY = 'WARNING: This human says "on my way" from the sofa, then gets ready as if the lie created urgency.'


def build_payload():
    payload = ENTRY.encode("utf-8")
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 180, "label length outside the gate"
    assert len(words) <= 25, "label has too many words"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "label must stay on one line"
    assert ENTRY == ENTRY.strip() and ENTRY, "label must not be blank or padded"
    assert payload.decode("utf-8") == ENTRY, "label must round-trip as UTF-8"
    return payload


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(build_payload())


if __name__ == "__main__":
    main()
