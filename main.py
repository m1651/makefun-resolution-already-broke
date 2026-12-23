"""Write one funny line about a New Year's resolution already broken."""

from pathlib import Path

LINE = (
    "My New Year's resolution: no takeout in January. On the 2nd, "
    "the driver greeted me by name, asked about my cat, "
    "and handed me my usual, no receipt needed."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Validate the line and write it as UTF-8 to the required output path."""
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
