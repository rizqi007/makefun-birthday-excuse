"""Funniest excuse for forgetting someone's birthday, in one line."""

import os

ENTRY = (
    "I remembered yesterday, rehearsed your perfect birthday message "
    "in the shower, and watched it rinse down the drain."
)


def main() -> None:
    """Write the entry to /output/entry.txt when available, else print it."""
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    else:
        print(ENTRY)


if __name__ == "__main__":
    main()
