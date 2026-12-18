"""Shared lazy attribute loading for subpackage `__init__.py` files."""

import importlib
import sys
import types


class _LazyModule(types.ModuleType):
    """Module that keeps exported names when a same-named submodule is imported."""

    def __getattribute__(self, name: str):
        namespace = super().__getattribute__("__dict__")
        mapping = namespace.get("__lazy_attr_to_submodule__")
        if mapping is not None and name in mapping:
            value = namespace.get(name)
            if isinstance(value, types.ModuleType):
                value = getattr(value, name)
                namespace[name] = value
                return value
        return super().__getattribute__(name)


def lazy_import(package_name: str, submodules: dict[str, list[str]]):
    """Create a `__getattr__` that loads subpackage modules on first use."""
    attr_to_submodule = {
        attr: submodule for submodule, attrs in submodules.items() for attr in attrs
    }
    package = sys.modules[package_name]
    package.__dict__["__lazy_attr_to_submodule__"] = attr_to_submodule
    package.__class__ = _LazyModule

    def __getattr__(name: str):  # noqa: N807
        submodule = attr_to_submodule.get(name)
        if submodule is None:
            msg = f"Module {package_name!r} has no attribute {name!r}"
            raise AttributeError(msg)
        module = importlib.import_module(f"{package_name}.{submodule}")
        value = getattr(module, name)
        package.__dict__[name] = value
        return value

    return __getattr__
