"""Typing dots, then nothing: the one-liner; writes entry.txt."""
import os

LINE = "Those dots stopped and I already rehearsed three replies, ate the last dumpling, and forgave you twice."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
