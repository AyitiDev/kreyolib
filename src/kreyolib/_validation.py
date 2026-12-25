"""Shared runtime input type validation for public kreyolib APIs."""

import reprlib

from kreyolib.exceptions import InvalidInputError


def validate_inputs(
    function_name: str,
    items: list[tuple[object, tuple[type, ...]]],
) -> None:
    """Check top-level argument types and raise one error for all mismatches.

    Args:
        function_name: Name of the public function being validated.
        items: Pairs of ``(value, allowed_types)`` to check with ``isinstance``.

    Raises:
        InvalidInputError: If any value does not match its allowed types.
    """
    errors = []
    for index, (value, allowed_types) in enumerate(items, start=1):
        if not isinstance(value, allowed_types):
            expected = " or ".join(t.__name__ for t in allowed_types)
            errors.append(
                f"{index}) expected {expected}; "
                f"received {type(value).__name__} "
                f"(input={reprlib.repr(value)})"
            )

    if errors:
        raise InvalidInputError(
            f"{len(errors)} validation error(s) for {function_name}.\n"
            + "\n".join(errors)
        )
