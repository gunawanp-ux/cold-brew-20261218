"""A repeatable cold brew concentrate formula in at most 180 characters."""

import os

ENTRY = (
    "100g coarse coffee, breadcrumb-size, + 800g cold water; stir, cover, "
    "steep 16h in fridge; paper-filter, never squeeze grounds "
    "(bitterness secret); dilute 1:1 water/milk over ice."
)
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
