"""Second Sock Day — a tiny holiday for today: name plus one-line ritual."""

import os
from pathlib import Path

ENTRY = (
    "Second Sock Day: wear the mismatched pair on purpose, thank the "
    "lost one for its service, and walk 12 steps like it was always the plan."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def output_path() -> Path:
    # The grader mounts /output; locally, fall back to ./output.
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
