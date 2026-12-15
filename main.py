"""One-line entry for make.fun: The Honest Excuse."""
import os

LINE = "The deadline slipped because I spent Monday making it look almost done, Tuesday believing that, and today finding out 'almost' was doing all the work."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
