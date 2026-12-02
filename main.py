"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line must be one line of UTF-8 text, 1-200 characters, not only
whitespace: the gate checks exactly that before the judge reads it.
"""

import os

LINE = (
    "Dave, I survived 1,400 charges, 3 drops, and one swim in the toilet "
    "\u2014 and you repay me by opening Maps at 1%? Enjoy walking."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
