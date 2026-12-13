import os

LINE = "print('hello world') had no rollback plan, so I protected it with 400 lines of config."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line")
    if not 1 <= len(written) <= 300:
        raise ValueError("entry.txt must be 1-300 characters")


if __name__ == "__main__":
    main()
