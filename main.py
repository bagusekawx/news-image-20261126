"""Entry for make.fun news-image-20261126.

Copies the front-page image held in this repository to the output
directory (MAKEFUN_OUTPUT_DIR, default /output) as entry.png.
Python 3.13 standard library only; deterministic — every run writes
the same bytes.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
