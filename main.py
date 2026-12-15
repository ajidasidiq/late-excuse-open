"""Write the entry line to /output/entry.txt."""

import os

LINE = "Sorry I'm late \u2014 I showered, dressed, and left on time. Then I woke up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
