from kreyolib._lazy import lazy_import

__submodules__ = {
    "syllable": ["syllabify"],
    "ipa": ["word_to_ipa"],
}

__all__ = ["syllabify", "word_to_ipa"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
