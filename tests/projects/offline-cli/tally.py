"""Print the number of non-empty lines in a local UTF-8 file."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    with args.file.open(encoding="utf-8") as source:
        print(sum(bool(line.strip()) for line in source))


if __name__ == "__main__":
    main()
