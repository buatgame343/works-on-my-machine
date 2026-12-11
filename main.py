#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os

ENTRY = "It works on my machine — the only laptop on Earth where the database is still called 'test', the clock says 2023, and the button has never been clicked twice."


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be exactly one line")
    if not line:
        raise ValueError("Entry must not be empty")
    # The brief requires the line to be the excuse after "it works on my machine".
    lowered = line.lower()
    if "works on my machine" not in lowered:
        raise ValueError("Entry must be an excuse after 'it works on my machine'")
    # The gate allows at most 200 characters.
    if len(line) > 200:
        raise ValueError("Entry is too long for one line")

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Verify the written file round-trips byte-identically.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (line + "\n").encode("utf-8"):
        raise ValueError("entry.txt does not match the entry line")

    print(f"Wrote {out_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
