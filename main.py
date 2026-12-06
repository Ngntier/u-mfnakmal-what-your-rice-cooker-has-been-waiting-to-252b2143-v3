"""Write the rice cooker's one-line confession to entry.txt.

Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = (
    # The joke lands on the last three words: six years of the same
    # mistake, blamed on the machine, finally tallied out loud.
    "I've watched you rinse me twice, forget to press cook, "
    "and blame me for the crunch \u2014 for six years."
)


def main() -> None:
    # Gate: one line, 1-140 characters, not only whitespace.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} outside 1-140"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
