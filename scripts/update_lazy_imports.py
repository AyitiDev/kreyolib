"""Regenerates lazy-import package `__init__.py` files.

Each subpackage keeps an `__submodules__` map and an `__all__` list. This script
writes a small `__init__.py` that uses the shared `lazy_import` helper, then
formats the files with ruff.

Usage:
    python scripts/update_lazy_imports.py
"""

import ast
import json
import shutil
import subprocess
import sys
from pathlib import Path

MAX_SINGLE_LINE = 75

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


def read_values(path: Path) -> tuple[dict[str, list[str]], list[str]]:
    """Read the `__submodules__` and `__all__` literals from an init file."""
    values = {}
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in tree.body:
        if not isinstance(node, ast.Assign) or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if name in {"__submodules__", "__all__"}:
            values[name] = ast.literal_eval(node.value)
    return values["__submodules__"], values["__all__"]


def format_names(names: list[str], indent: str) -> str:
    """Format a list of string names as a compact or multiline Python list."""
    single = "[" + ", ".join(json.dumps(name) for name in names) + "]"
    if len(single) <= MAX_SINGLE_LINE:
        return single
    inner = ",\n".join(f"{indent}    {json.dumps(name)}" for name in names)
    return f"[\n{inner},\n{indent}]"


def format_init(submodules: dict[str, list[str]], all_names: list[str]) -> str:
    """Build the content of a lazy-import package init file."""
    lines = [
        "from kreyolib._lazy import lazy_import",
        "",
        "__submodules__ = {",
    ]
    for module, attrs in submodules.items():
        names = ", ".join(json.dumps(attr) for attr in attrs)
        lines.append(f"    {json.dumps(module)}: [{names}],")
    lines.extend(
        [
            "}",
            "",
            f"__all__ = {format_names(all_names, '')}",
            "",
            "__getattr__ = lazy_import(__name__, __submodules__)",
            "",
            "",
            "def __dir__():",
            "    return __all__",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    init_files = []
    for subpackage in SUBPACKAGES:
        path = PACKAGE_ROOT / subpackage / "__init__.py"
        submodules, all_names = read_values(path)
        path.write_text(format_init(submodules, all_names), encoding="utf-8")
        init_files.append(str(path))

    ruff = shutil.which("ruff")
    if ruff:
        subprocess.run([ruff, "format", *init_files], check=True)  # noqa: S603
    else:
        print("ruff not found; skipped formatting.", file=sys.stderr)

    print(f"Updated {len(init_files)} lazy import files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
