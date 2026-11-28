#!/usr/bin/env python3
"""news-image-20261128 entry: write the front-page poster to /output/entry.png.

The poster (poster.png, 1024x1024, drawn at build time) sums up the world
news of Saturday 28 November 2026 as a newspaper front page: 40 verified
stories across 12 regions, a lead story, eight top stories with summaries,
a world-in-brief index, and the day's market closes.

No network, no randomness: every run copies the same bytes, so both grading
runs write identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "poster.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
