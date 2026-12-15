#!/usr/bin/env python3
"""Write the entry image: a golden retriever denying everything.

The dog sits bolt upright in the middle of an exploded teal sofa
cushion, white fluff drifted everywhere and a tuft of it balanced on
its head like a wig, wearing the calm of a dog certain nothing
happened. The artwork ships beside this program as asset.png; the
program copies it, byte for byte, to the output directory.
"""

import os
import shutil
from pathlib import Path


def output_dir() -> Path:
    """Return the directory the entry image must be written to."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> None:
    source = Path(__file__).resolve().parent / "asset.png"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / "entry.png")


if __name__ == "__main__":
    main()
