"""Regenerates lazy-import package `__init__.py` files with mkinit.

Each subpackage keeps an `__submodules__` map that lists the public names to
expose. This script runs `mkinit --lazy --nomods` on every subpackage and then
formats the generated files with ruff.

Usage:
    python scripts/update_lazy_imports.py
"""

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_ROOT = ROOT / "src" / "kreyolib"
SUBPACKAGES = [
    "tagger",
    "normalize",
    "phonetics",
    "tokenize",
    "tokenize/bpe",
    "convert",
    "corpus",
]


def main() -> int:
    if importlib.util.find_spec("mkinit") is None:
        print("mkinit is not installed. Install dev dependencies first.", file=sys.stderr)
        return 1

    targets = [PACKAGE_ROOT / subpackage for subpackage in SUBPACKAGES]
    for target in targets:
        subprocess.run(  # noqa: S603
            [sys.executable, "-m", "mkinit", str(target), "--lazy", "--nomods", "-w"],
            check=True,
        )

    init_files = [str(target / "__init__.py") for target in targets]
    ruff = shutil.which("ruff")
    if ruff:
        subprocess.run([ruff, "format", *init_files], check=True)  # noqa: S603
    else:
        print("ruff not found; skipped formatting.", file=sys.stderr)

    print(f"Updated {len(init_files)} lazy import files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
