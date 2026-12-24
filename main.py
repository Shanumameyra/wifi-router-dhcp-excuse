"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, your call's DHCP lease expired mid-sentence, so I "
    "reassigned your voice to the smart fridge; it's keeping "
    "your feelings cold."
)


def main() -> None:
    # Gate: one line, 1..160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
