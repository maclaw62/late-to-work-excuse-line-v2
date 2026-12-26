"""One-line excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late — my GPS said twelve minutes, my coffee said sit down, "
    "and unfortunately coffee has seniority."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # one line, kept short and speakable


if __name__ == "__main__":
    main()
