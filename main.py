#!/usr/bin/env python3
"""Write the poem to $MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 harness).

Deterministic, no dependencies, no network. Never chmod the output
directory itself (the grader sandbox runs as nobody and the directory is
root-owned); only the entry.txt file we create gets a mode set.
"""

import os
import sys

POEM = """I wrote it at 2 a.m., thumb hovering over send:
"I miss you. I was wrong. Come home."
I read it back and heard how small it sounded —
three short sentences couldn't carry two whole years.
So I deleted it, word by word, till the screen went blank
and typed instead: "Hope you're doing well."
You answered "You too." in under a minute.
That was the last thing we ever said.
"""


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = os.path.join(out_dir, "entry.txt")

    text = POEM.strip() + "\n"
    if not text.strip():
        print("error: poem is empty", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: poem is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if len(text) > 2000:
        print(f"error: poem is {len(text)} chars, over the 2000 limit",
              file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
