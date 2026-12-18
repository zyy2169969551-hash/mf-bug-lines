import os

LINE = "Bug: app deleted my file right after I clicked 'Delete file' and then confidently clicked 'Yes, I'm sure' twice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
