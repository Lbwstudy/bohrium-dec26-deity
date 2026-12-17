#!/usr/bin/env python3
"""Root-level CLI shim delegating to scripts/make_figure.py."""
import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parent / "scripts" / "make_figure.py"), run_name="__main__")
