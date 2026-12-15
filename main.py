"""One-line entry for make.fun: The Honest Excuse."""
import os

LINE = "The deadline slipped because Monday I made it look almost done, Tuesday I believed that, and today I learned 'almost' was doing all the work."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
