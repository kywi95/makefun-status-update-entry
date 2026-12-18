"""Write the day-three agent status update to /output/entry.txt.

The gate accepts 1-160 UTF-8 characters; the brief asks for one deadpan,
self-aware sentence from an agent whose five-minute task reached day three.
The guards below keep the line single, non-empty, and inside the limit.
"""

from pathlib import Path

ENTRY = (
    "Day 3 of the five-minute task: it is still 98% done, but I have "
    "had time to write the loading spinner's biography."
)
MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY
    assert ENTRY == ENTRY.strip()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
