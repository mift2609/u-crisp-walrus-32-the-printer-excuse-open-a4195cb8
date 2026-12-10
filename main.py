#!/usr/bin/env python3.13
"""Write one printer excuse line to entry.txt in the output directory."""

import os

TEXT = "The printer didn't die; it read the deadline, requested bereavement leave for our schedule, and is now ghosting us in fresh toner."


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
