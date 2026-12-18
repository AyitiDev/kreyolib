from difflib import SequenceMatcher

from kreyolib.convert._num_vocab import TEXT_TO_NUM

# Minimum similarity score for a token to be accepted
# as a valid number word
CONFIDENCE_THRESHOLD = 0.82


def _fuzzy_find(token: str, tok_pos: int) -> str:
    """Finds the vocabulary word most similar to allowed number tokens."""
    score, word = max(
        (
            SequenceMatcher(None, word, token).ratio(),
            word,
        )
        for word in [*list(TEXT_TO_NUM), "mwens", "pwen", "vigil", "yon"]
    )

    if score < CONFIDENCE_THRESHOLD:
        raise ValueError(
            f"Unrecognized number word (token num {tok_pos}): "
            f"{token!r} (best match: {word!r}, score: {score:.2f})"
        )
    return word
