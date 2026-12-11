#!/usr/bin/env python3
"""3-Ingredient Home Recipe That Tastes Expensive (make.fun).

Writes one line -- a 3-ingredient home recipe -- to /output/entry.txt.
The line: brown-butter scrambled eggs (eggs, butter, flaky salt),
elevated by the trick of browning the butter and cooking low and slow.
No network, no input files, no dependencies: the line is embedded below.
"""
import os
import sys

ENTRY = (
    "Brown-butter scrambled eggs: whisk eggs, melt butter until nutty, "
    "cook low and slow, finish with flaky salt \u2014 silky, rich, "
    "tastes like a Paris bistro."
)

def main() -> int:
    if not (1 <= len(ENTRY) <= 160):
        print(f"entry is {len(ENTRY)} chars, must be 1-160", file=sys.stderr)
        return 1
    if ENTRY.count("\n") != 0:
        print("entry must be one line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the round trip: what landed on disk must be the exact line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt on disk differs from the recipe line"
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
