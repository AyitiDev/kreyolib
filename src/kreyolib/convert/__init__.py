from kreyolib._lazy import lazy_import

__submodules__ = {
    "num_to_text": ["num_to_text"],
    "text_to_num": ["text_to_num"],
    "datetime_to_text": ["datetime_to_text"],
    "text_to_datetime": ["text_to_datetime"],
}

__all__ = ["datetime_to_text", "num_to_text", "text_to_datetime", "text_to_num"]

__getattr__ = lazy_import(__name__, __submodules__)


def __dir__():
    return __all__
