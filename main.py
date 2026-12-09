"""Famous Last Words Before Prod Breaks.

Outputs one original one-liner: the last thing someone says right
before production breaks. Deterministic, no network, no input.
"""

import os

ENTRY = "It's Friday, the tests are green, and this one-line change is too small to break anything."

if not 1 <= len(ENTRY) <= 140:
    raise ValueError(
        f"entry must be 1-140 characters, got {len(ENTRY)}"
    )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
