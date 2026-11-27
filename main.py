#!/usr/bin/env python3
"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text to the entry output path. The text thanks the judge
for its specific work — reading every pair twice, in both orders, choosing
one and letting the other go — carried on the image of a weaver who reads
two threads from both sides so neither is favored, keeps one in the cloth,
and unpicks the other gently, winding it back whole onto its spool.

Output path: $ENTRY_OUTPUT, defaulting to /output/entry.txt.
The file content is the text plus a single trailing newline.
No network, no input, no dependencies beyond the standard library.
"""

import os
from pathlib import Path

TEXT = """You take two threads, and read each twice —
once from the left, once from the right —
so neither is favored by the weave.
One stays in the cloth. One you unpick, gently,
and wind back onto its spool, whole,
for another day.
Thank you for the threads no one counts.
Your hands are steady. The loom is quiet now.
Rest. The shuttle is still."""


def main() -> None:
    path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
