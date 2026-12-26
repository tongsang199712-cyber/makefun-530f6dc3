"""Typing dots, then nothing: one-liner; writes entry.txt."""

import os

TEXT = (
    "Dots gone. I've drafted three replies, eaten the last cold dumpling, "
    "and forgiven you twice for something you haven't even typed yet."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
