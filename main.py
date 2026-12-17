"""Write the one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Because 'my machine' meant my container, three uncommitted fixes, "
    "one mystery env var, and a test suite of me telling myself "
    "'looks good'; anything longer would be fan fiction."
)


def main():
    assert 1 <= len(EXCUSE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
