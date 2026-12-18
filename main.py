"""One Line: The Fridge at Midnight.

Writes a single funny one-line take on opening the fridge at midnight
to /output/entry.txt (1-280 characters, per the competition gate).
"""

import os

LINE = (
    "The fridge light clicks on at midnight like a spotlight, catching me "
    "eating cold pizza over the sink \u2014 a raccoon with a mortgage and "
    "no witnesses."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    # Self-check against the competition gate: UTF-8 text of 1-280
    # characters, a single line, not only white space.
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
