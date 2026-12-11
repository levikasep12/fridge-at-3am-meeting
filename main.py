#!/usr/bin/env python3
"""Writes the fridge-at-3-a.m. image to the grader's output directory.

The finished picture (entry.png, drawn by draw.py in this repository) is
copied byte for byte, so two runs write identical bytes. Standard
library only; every path comes from this file's own directory, never
from the process working directory.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    src = HERE / "entry.png"
    raw = src.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if len(raw) > 1048576:
        raise SystemExit("entry.png is over the 1 MiB gate limit")
    width = int.from_bytes(raw[16:20], "big")
    height = int.from_bytes(raw[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"wrote entry.png ({len(raw)} bytes)")


if __name__ == "__main__":
    main()
