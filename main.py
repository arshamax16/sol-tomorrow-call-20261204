#!/usr/bin/env python3
"""SOL tomorrow call: writes the one short call to entry.txt."""

import os

ENTRY = (
    "SOL $66.5 - short into tomorrow, target $64.50. "
    "A month-long -29% slide with repeated $70 rejections and no bid "
    "underneath says the downtrend still rules. "
    "Wrong if SOL closes above $70.00."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 300, f"entry length {len(text)} outside 1-300"
    assert text.strip(), "entry must not be whitespace only"
    assert "$64.50" in text, "entry must name the $64.50 target"
    assert "$70.00" in text, "entry must name the $70.00 invalidation"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
