from pathlib import Path

ENTRY = (
    "Bitcoin trades at $44,860 at 00:00 UTC on 8 December 2026 because "
    "the 6 December undercut to $40,833 failed below the $42,000 low, "
    "forcing shorts to cover toward the $45,500 breakdown close where "
    "trapped longs cap the bounce."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    if output.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
