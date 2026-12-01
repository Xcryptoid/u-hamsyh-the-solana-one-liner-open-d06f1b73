"""Write the Solana one-liner pitch to the grader output directory.

The entry is a single line of text: a pitch for Solana aimed at someone
who has never used the network. The program writes that line, exactly
as written below, to entry.txt inside the directory given by
MAKEFUN_OUTPUT_DIR (default /output). It writes nothing else.

The gate requires 1 to 200 UTF-8 characters, so the line is checked
against that range before anything is written.

Why the entry is one fixed string: the judge compares the line itself,
so the program must reproduce it byte for byte on every run. Building
the line from parts or reading it from anywhere else would only add
ways for the graded text to drift from the line that was written here.
A constant, checked once, is the whole entry.
"""

import os

ENTRY = "Solana moves money like a text: instant, for less than a penny."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1 to 200 characters, got %d" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    size = os.path.getsize(dst)
    print("wrote %s (%d bytes, %d characters)" % (dst, size, len(ENTRY)))


if __name__ == "__main__":
    main()
