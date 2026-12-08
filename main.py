#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
``entry.txt`` in the output directory: ``$MAKEFUN_OUTPUT_DIR`` when
set, otherwise ``/output`` (the directory the grader provides).

The line is one sentence, plain words, something a person beginning
again can act on today: finish one small thing, and let that one
honest win show you how to begin again.
"""

import os

ADVICE = (
    "Pick one small thing you can finish today, "
    "and let that single honest win teach you how to begin again."
)

# The gate requires 1 to 120 characters, not only white space.
assert 1 <= len(ADVICE) <= 120, "advice must be 1-120 characters"
assert ADVICE.strip(), "advice must not be only white space"
assert ADVICE.count(".") == 1 and ADVICE.endswith("."), "one sentence"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")
    print(f"Wrote {len(ADVICE)} characters to {path}")


if __name__ == "__main__":
    main()
