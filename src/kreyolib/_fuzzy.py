from difflib import SequenceMatcher


def fuzz_find(
    token: str,
    tokens: list[str],
    min_score: float = 0.82,
) -> str | None:
    """Return the token most similar to the input, or None below min_score."""
    if not tokens:
        return None

    score, word = max(
        (
            SequenceMatcher(None, candidate, token).ratio(),
            candidate,
        )
        for candidate in tokens
    )

    return word if score >= min_score else None
