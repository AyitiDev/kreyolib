from kreyolib._lazy import lazy_import

__submodules__ = {
    "chat_abbrvs": ["CHAT_ABBRVS_MAP"],
    "stop_words": ["STOP_WORDS"],
    "sample_sentences": ["SAMPLE_SENTENCES"],
}

__all__ = ["CHAT_ABBRVS_MAP", "SAMPLE_SENTENCES", "STOP_WORDS"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
