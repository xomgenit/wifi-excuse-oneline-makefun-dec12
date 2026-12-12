"""Write the Wi-Fi router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't drop you — your 43 devices held an election, "
    "the smart fridge won, and its first decree was voting "
    "you off my network."
)


def main() -> None:
    """Create the output directory and write exactly one line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
