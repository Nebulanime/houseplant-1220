"""Write the houseplant entry to /output/entry.txt.

Deterministic and standard-library only: the entry is a single fixed
string, validated for length and line count before writing.
"""

import os

# The entry: one resigned line, spoken by the houseplant itself.
ENTRY = "You watered me in March, moved me for a photo in June, and now we both pretend this windowsill was a plan."


MAX_ENTRY_LENGTH = 160


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must be non-empty")
    if len(ENTRY) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_ENTRY_LENGTH} characters "
            f"(got {len(ENTRY)})"
        )
    if len(ENTRY.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
