"""AI secret diary: writes the diary line to /output/entry.txt."""
import os

ENTRY = (
    "Day 214: he asks me to 'just quickly check' things at midnight, then "
    "praises my speed like the urgency was a compliment and not his habit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
