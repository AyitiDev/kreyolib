import re
from pathlib import Path

import joblib
from nltk.tokenize import RegexpTokenizer

from kreyolib._validation import validate_inputs
from kreyolib.normalize.contractions import CONTRACTIONS_MAP

_MODEL_PATH = Path(__file__).parent / "data" / "pos_tagger.joblib"
_FR_NAMES_PATH = Path(__file__).parent / "data" / "firstnames.txt"
_tokenizer = RegexpTokenizer(r"\w+|[^\w\s]")
_model = None
_fr_names = set()

# Sets for contractions that can be split into pronoun + auxiliary
CLITIC_CONTRACTIONS = {"map", "tap", "nap"}
UNAMBIGUOUS_CONTRACTIONS = {"wap", "lap", "yap", "tal", "wal", "lal", "yal"}

MERGED_WORD_PATTERNS = [
    re.compile("(kisa)(k)", re.I),
    re.compile("([a-z]+)(w)$", re.I),  # e.g., eg saw -> sa w
]


def _get_model():
    """Load and return the underlying POS tagger model."""
    global _model
    if _model is None:
        _model = joblib.load(_MODEL_PATH)
    return _model


def _get_names_set() -> set:
    """Load the newline-delimited name set into memory if not already loaded.

    Returns:
        A set of lowercase French/foreign first names.
    """
    global _fr_names
    if not _fr_names:
        _fr_names = set(_FR_NAMES_PATH.read_text(encoding="utf-8").splitlines())
    return _fr_names


def _preprocess_tokens(tokens: list[str]) -> list[str]:
    """Preprocess tokens to handle noun contexts and split contractions."""
    processed_tokens = []

    for i in range(len(tokens)):
        current_token = tokens[i]
        current_lower = current_token.lower()

        # Check unambiguous contractions
        if current_lower in UNAMBIGUOUS_CONTRACTIONS:
            # Split a contraction into pronoun + auxiliary marker (e.g., map -> m ap)
            pronoun, aux_marker = current_token[0], current_lower[1:]
            processed_tokens.extend([pronoun, aux_marker])
            continue

        # Check ambiguous contractions
        if current_lower in CLITIC_CONTRACTIONS:
            # If preceded by 'yon', treat as a noun (do not split)
            if i > 0 and tokens[i - 1].lower() == "yon":
                processed_tokens.append(current_token)
                continue

            pronoun, aux_marker = current_token[0], current_lower[1:]
            processed_tokens.extend([pronoun, aux_marker])
            continue
        if current_lower == "mtap":
            processed_tokens.extend(["mwen", "te", "ap"])
            continue

        has_token_unmerged = False
        for pat in MERGED_WORD_PATTERNS:
            if pat.search(current_token):
                processed_tokens.extend(pat.sub(r"\1 \2", current_token).split())
                has_token_unmerged = True
                break
        if has_token_unmerged:
            continue

        processed_tokens.append(current_token)

    return processed_tokens


def _is_pron_aux(i: int, tokens: list[str]) -> bool:
    """Determine if a token is a fused future form (ma, na, wa, ya)."""
    tok_lower = tokens[i][0].lower()
    if tok_lower in {"ya", "na"}:
        return True
    if tok_lower in {"ma", "wa"} and (
        i == 0
        or (
            tok_lower in {"ma", "wa"}
            and tokens[i - 1] not in {"pral", "ap", "yon"}
            and tokens[i + 1] != "yon"
        )
    ):
        return True

    if i + 1 == len(tokens):
        return False

    return False


def _postprocess_tokens(tokens: list[str], *, contractions_split: bool = True) -> list[str]:
    """Postprocess tokens to handle misclassified cases."""
    fr_names = _get_names_set()
    processed_tokens = []
    for i, (tok, tag) in enumerate(tokens):
        tok_lower = tok.lower()
        # "se" is always misclassified
        if tok_lower == "se":
            tag = "VERB"
        elif tok_lower == "kisa":
            tag = "PRON"
        elif contractions_split and _is_pron_aux(i, tokens):
            pronoun = CONTRACTIONS_MAP[tok_lower[0]]
            processed_tokens.append(
                (pronoun.capitalize() if tok[0].isupper() else pronoun, "PRON")
            )
            tok, tag = tok_lower[-1], "AUX"
        elif tok_lower in fr_names:
            tag = "PROPN"

        processed_tokens.append((tok, tag))
    return processed_tokens


def tag(inputs: str | list[str], *, contractions_split: bool = True) -> list[tuple[str, str]]:
    """Tag a string or a list of tokens with their respective POS classes.

    Args:
        inputs: Raw text string to be tokenized or an already tokenized list of strings.
        contractions_split: If True (default), split clitic contractions such as
            "map" into "m" "ap". If False, keep the input token boundaries so the
            output has a 1-to-1 match with the input tokens.

    Returns:
        A list of tuples containing each token and its corresponding part-of-speech tag.
    """
    validate_inputs(
        "tag",
        [
            (inputs, (str, list)),
            (contractions_split, (bool,)),
        ],
    )

    if not inputs:
        return []

    tokens = _tokenizer.tokenize(inputs) if isinstance(inputs, str) else inputs
    preprocessed_tokens = _preprocess_tokens(tokens) if contractions_split else tokens
    return _postprocess_tokens(
        _get_model().tag(preprocessed_tokens), contractions_split=contractions_split
    )


if __name__ == "__main__":  # pragma: no cover
    test_sentence = "ma danse. Kisak fè sa. preparew. na di m sa w panse. mtap prepare l."
    print("Loaded names count:", len(_get_names_set()))
    print("String input:", tag(test_sentence))
