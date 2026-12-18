from kreyolib._lazy import lazy_import

__submodules__ = {
    "bpe": ["bpe_tokenize"],
}

__all__ = ["bpe_tokenize"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
