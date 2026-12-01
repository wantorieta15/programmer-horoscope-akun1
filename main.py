"""Funniest One-Line Programmer Horoscope -- Make Fun entry (Akun 1).

Writes a single one-line programmer horoscope (117 characters,
inside the 1-159 character gate) to entry.txt.

Pure standard library; no network access, no secrets, no files
read from outside this repository.
"""

import os

ENTRY = "Taurus: the stars bless your Friday 4:59 p.m. deploy \u2014 production stays up, but your evening plans file a bug report."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
