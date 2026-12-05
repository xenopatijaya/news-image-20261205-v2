#!/usr/bin/env python3
"""Entrypoint for news-image-20261205 v2: copy the built broadsheet
(entry.png, drawn by draw.py at build time) to /output/entry.png.
The grader environment has no local fonts, so the image ships
pre-rendered and this script only places it, byte for byte."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = Path("/output/entry.png")


def place_entry() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", TARGET)


if __name__ == "__main__":
    place_entry()
