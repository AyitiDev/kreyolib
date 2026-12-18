"""Shared lazy attribute loading for subpackage `__init__.py` files."""

import importlib
import sys


def lazy_import(package_name: str, submodules: dict[str, list[str]]):
    """Create a `__getattr__` that loads subpackage modules on first use."""
    attr_to_submodule = {
        attr: submodule for submodule, attrs in submodules.items() for attr in attrs
    }

    def __getattr__(name: str):  # noqa: N807
        submodule = attr_to_submodule.get(name)
        if submodule is None:
            msg = f"Module {package_name!r} has no attribute {name!r}"
            raise AttributeError(msg)
        module = importlib.import_module(f"{package_name}.{submodule}")
        value = getattr(module, name)
        vars(sys.modules[package_name])[name] = value
        return value

    return __getattr__
