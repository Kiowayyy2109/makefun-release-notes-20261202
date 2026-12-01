"""Release Notes From Real Life entry.

Writes a single changelog line (at most 160 characters) about an everyday
habit to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Python 3 standard library only. No network access. Deterministic.
"""

import os
import sys

ENTRY = "v4.1.2: Closed 47 browser tabs; reopened 46 within the hour, 1 remains as a monument."

MAX_CHARS = 160


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(ENTRY), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        print("error: written file does not match entry", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
