"""File input debugger exercise. One comparison is intentionally wrong."""

import argparse
from pathlib import Path

ROOT = Path(__file__).parent


def first_over(values, limit):
    for value in values:
        if value >= limit:
            return value
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", nargs="?", type=Path, default=ROOT / "input.txt")
    args = parser.parse_args()

    lines = args.input_file.read_text(encoding="utf-8").splitlines()
    values = [int(line) for line in lines if line.strip()]
    print(first_over(values, 10))


if __name__ == "__main__":
    main()
