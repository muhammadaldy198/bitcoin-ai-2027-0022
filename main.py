from pathlib import Path

# A single dated forecast, written exactly as stated.

LINE = "By Dec 31, 2027, AI firms will buy 3 of the 10 largest Bitcoin miners and convert 40% of their power capacity to GPU hosting."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
