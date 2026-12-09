#!/usr/bin/env python3
"""The funniest excuse for missing a deadline, in one sentence.

The entry is written to entry.txt in the output directory and printed,
so the judge reads exactly the one-sentence excuse above.

Why this line: 4:59 and one comma are tiny, specific, and sayable out
loud, which makes the midnight escalation funny instead of stock.
'Resurfaced' turns a small edit into a disappearance, and the brand-new
introduction is the part nobody asked for. One scene, one small comma,
one very large twist.
"""

import os

# The entry text is fixed; writing it to entry.txt is the whole program.
# It is split across lines here only so the source stays readable; the
# joined text is the exact one sentence the judge reads (111 characters).
ENTRY = (
    "Sorry it's late: I opened it at 4:59 to add one comma and "
    "resurfaced at midnight with a brand-new introduction."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
