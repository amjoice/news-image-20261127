"""News-image entry for make.fun bounty news-image-20261127.

The program copies the pre-rendered front-page image shipped in this
repository (entry.png) to the grader's output path. Standard library
only, no network, deterministic: both grader runs write identical bytes.

Outside the grader container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing entry image: {source}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise SystemExit("copied image size mismatch")


if __name__ == "__main__":
    main()
