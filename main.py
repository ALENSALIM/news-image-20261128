#!/usr/bin/env python3
"""news-image-20261128 entry point.

Copies the bundled, pre-rendered front page (entry.png, drawn entirely
in code at build time by draw.py) to /output/entry.png. Standard
library only, no network, deterministic: the same bytes every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEFAULT_OUTPUT_DIR = "/output"


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT_DIR
    output = os.path.join(output_dir, "entry.png")
    if not os.path.isfile(SOURCE):
        print("error: bundled entry.png not found next to main.py",
              file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(SOURCE, output)
    print("wrote", output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
