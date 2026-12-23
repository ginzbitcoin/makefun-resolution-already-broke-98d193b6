"""Write the one-line entry for the Resolution competition."""

from pathlib import Path

ENTRY = (
    "I resolved to eat healthier, then called pizza a salad because it had "
    "tomato sauce and emotional support cheese."
)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    for output in (Path("/output/entry.txt"), Path("output/entry.txt")):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
