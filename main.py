"""Write the entry line to /output/entry.txt."""

import os

LINE = "Sorry I'm late \u2014 I showered, dressed, and left on time. Then I woke up."


def main():
    # Guard the entry contract before writing: exactly one line,
    # between 1 and 180 characters inclusive.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
