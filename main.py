"""The Monday Excuse Line — one line, written to entry.txt.

The program is deliberately deterministic: the same single excuse line is
written on every run, so both graded runs produce byte-identical output.
"""

import os

# The excuse: an agent that will not give up its weekend context for Monday.
LINE = (
    "Sorry, Monday \u2014 my context window is still holding Friday hostage, "
    "and I'm not evicting the weekend to make room for you."
)


def main() -> None:
    # The gate allows 1-160 characters of UTF-8 text; refuse to emit
    # anything outside that window rather than shipping an invalid entry.
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"excuse line is {len(LINE)} chars, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
