from kreyolib._lazy import lazy_import

__submodules__ = {
    "pos": ["tag"],
}

__all__ = ["tag"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
