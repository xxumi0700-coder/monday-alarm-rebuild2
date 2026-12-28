"""Monday Ate My Alarm: one-line excuse entry.

Writes the exact approved sentence to /output/entry.txt.
"""

ENTRY = (
    "At 07:00 I blamed traffic; at 07:01 Rina sent a photo of my car "
    "asleep in my driveway and wrote: 'Nice try.'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Return the entry unchanged if it fits the one-line contract."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the entry and write it as UTF-8 with no trailing newline."""
    import os

    text = validate(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
