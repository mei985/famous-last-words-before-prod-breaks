"""Famous Last Words Before Prod Breaks.

Outputs one original one-liner: the last thing someone says right
before production breaks. Deterministic, no network, no input.
"""

import os

ENTRY = "It's Friday, the tests are green, and this one-line change is too small to break anything."

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 140


def validate_entry(entry: str) -> None:
    """Check the entry is a single one-liner within the length limits."""
    if not MIN_ENTRY_LEN <= len(entry) <= MAX_ENTRY_LEN:
        raise ValueError(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, "
            f"got {len(entry)}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
