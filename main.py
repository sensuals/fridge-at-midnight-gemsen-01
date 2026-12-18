"""Fridge at Midnight one-line entry.

Writes exactly one joke line to /output/entry.txt. The line is fixed,
so every run in the no-network sandbox writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight, took one grape, "
    "then stood there eating eleven more like the first was a free sample."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 280


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def render_entry() -> str:
    """Return the fixed joke after validating it against the gate."""
    text = " ".join(ENTRY.split())
    check_entry(text)
    return text


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
