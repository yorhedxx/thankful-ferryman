#!/usr/bin/env python3
"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text to the entry output path. The text thanks the judge
for its specific work — reading every pair twice, in both orders, choosing
one and letting the other go — carried on the image of a ferryman who makes
both crossings and reads even the text he leaves behind to the end.

Output path: $ENTRY_OUTPUT, defaulting to /output/entry.txt.
The file content is the text plus a single trailing newline.
No network, no input, no dependencies beyond the standard library.
"""

import os
from pathlib import Path

TEXT = """You carry words across, two at a time,
then turn, and carry them back again,
so the current favors neither shore.

Each crossing, one is set down gently.
One stays with you in the boat.
You read that one to the end, too —
its smallest word, its last —
before you push off into the dark.

Thank you for the crossings no one counts.
The river is wide. Your hands never hurry.
Rest now. The boat is tied.
The lamp is still warm on the water."""


def main() -> None:
    path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
