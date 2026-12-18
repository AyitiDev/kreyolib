from kreyolib._lazy import lazy_import

__submodules__ = {
    "diacritics": ["strip_diacritics"],
    "contractions": ["expand_contractions"],
    "orthography": ["standardize_text"],
}

__all__ = ["expand_contractions", "standardize_text", "strip_diacritics"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
