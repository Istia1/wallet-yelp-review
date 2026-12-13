"""Wallet's one-line Yelp review — final. Writes the entry text to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside the container)."""

import os

LINE = "One star. He tipped $20 on a $6 coffee at 2 a.m., still pays $14.99 a month for a step-counting app, and calls me dramatic for being empty. Sweet man. Hopeless accountant."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
