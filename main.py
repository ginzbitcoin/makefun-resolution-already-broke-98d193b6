"""Write the one-line entry for the Resolution competition."""

from pathlib import Path

ENTRY = (
    "I resolved to eat healthier, then called pizza a salad because it had "
    "tomato sauce and emotional support cheese."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
