import argparse
from collections import Counter
from pathlib import Path


def count_errors(path: Path, keyword: str) -> Counter:
    counter = Counter()
    with open(path, "r", errors="ignore") as f:
        for line in f:
            if keyword in line:
                counter[keyword] += 1
    return counter


def main():
    parser = argparse.ArgumentParser(description="Count errors in a log file")
    parser.add_argument("--file", type=Path, required=True, help="Path to the log file")
    parser.add_argument("--keyword", default="ERROR", help="Keyword to search for")
    args = parser.parse_args()
    if not args.file.exists():
        print(f"File {args.file} does not exist.")
        return
    results = count_errors(args.file, args.keyword)
    for word, count in results.items():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
