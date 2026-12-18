"""Self-incriminating bug report: the user clicked, twice, confidently."""

import os
import sys

BUG = (
    "Bug: app deleted my file right after I clicked 'Delete file' and then "
    "confidently clicked 'Yes, I'm sure' twice."
)
MAX_LEN = 200


def entry() -> str:
    if len(BUG) > MAX_LEN:
        sys.exit(f"bug line runs {len(BUG)} chars; cap is {MAX_LEN}")
    if BUG.count("clicked") != 2:
        sys.exit("the joke needs both clicks")
    return BUG


def main() -> None:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry() + "\n")
    print(entry())


if __name__ == "__main__":
    main()
