"""Public exceptions raised by kreyolib."""


class KreyolibError(Exception):
    """Base class for all kreyolib exceptions."""


class InvalidInputError(KreyolibError, TypeError):
    """Raised when a public API receives an argument of the wrong type."""
