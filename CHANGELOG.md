# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),  
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.8.0] - 2026-12-25

### Added

- **Runtime input type validation** ([#40](https://github.com/AyitiDev/kreyolib/issues/40)): Public APIs now check top-level argument types and raise `InvalidInputError` with the expected type, actual type, and a truncated value. Every mismatch in a call is collected in one error.
- **Negative datetime offsets** ([#46](https://github.com/AyitiDev/kreyolib/pull/46)): `text_to_datetime()` recognizes `mwens` for past durations, with support for numeric and spelled-out counts and fuzzy spelling correction.
- **Standalone “now” expressions** ([#44](https://github.com/AyitiDev/kreyolib/pull/44)): `text_to_datetime()` now recognizes `kounye a`, `kounyea`, and `kounya` as the current datetime.

### Fixed

- **Dotted initialisms in word tokenization**: Keep uppercase initialisms such as `S.A.` and standalone initials followed by whitespace together as single tokens.
- **Decimal number tokenization in `word_tokenize()`** ([#42](https://github.com/AyitiDev/kreyolib/pull/42)): Updated `WORD_TOKENIZER` so dot- and comma-separated decimal numbers stay intact as single tokens while trailing sentence punctuation remains separate.

## [0.7.0] - 2026-12-19

### Added

- **Fuzzy spelling correction in `text_to_datetime()`**: Minor spelling errors in known date words are now corrected before parsing, such as `samddi` to `samdi` and `pwochén` to `pwochèn`. The new `fuzzy` flag defaults to `True`; set it to `False` to require exact spelling.
- **Contraction split control in POS tagging**: Added a `contractions_split` flag (default `True`) to `tag()`. When set to `False`, `tag()` skips contraction splitting and keeps a 1-to-1 match between input tokens and returned `(token, tag)` pairs.

### Changed

- **Lazy package imports**: Package `__init__.py` files for `tagger`, `normalize`, `phonetics`, `tokenize`, `tokenize.bpe`, `convert`, and `corpus` now load submodules on first use. They share one `lazy_import` helper in `src/kreyolib/_lazy.py`. Public names in `__all__` stay the same, and `scripts/update_lazy_imports.py` regenerates the files.
- **Sample sentence corpus source**: `SAMPLE_SENTENCES` now comes from the MIT-Haiti educational corpus (via CreoleVal, CC 4.0) instead of the CMU newswire corpus. The 1,000-sentence sample is rebuilt with the same fixed seed and filters.

### Fixed

- **`text_to_num()` number parsing**:
  - `yon` and `youn` now return `1`. Large-scale groups now parse correctly, so values like `yon milyon san mil` and `de milyon twa san karant senk mil sis san swasanndizuit` return the expected numbers. The return annotation and docstring now say `int | float`.
  - Large scales must now be in strictly descending order, and `san` can appear only once in each number group. Invalid forms now raise `ValueError`.
- **Relative date offsets in `datetime_to_text()`**: Relative expressions now use the correct delta and day counts. For example, `+1 day` returns `nan 1 jou`, `+8 days` returns `nan 8 jou`, and `-10 days` returns `sa gen 10 jou`.

## [0.6.0] - 2026-11-28

### Added

- **Current period date expressions** ([#22](https://github.com/AyitiDev/kreyolib/pull/22)): `text_to_datetime()` now recognizes `<unit> sa` expressions such as `mwa sa`, `semèn sa`, and `ane sa`, resolving them to the reference datetime.

### Fixed

- **Temporal adverb normalization** ([#21](https://github.com/AyitiDev/kreyolib/pull/21)): `standardize_text()` now normalizes the variant spellings `jodiya`/`jodya` to `jodi a` and `kounyeya`/`kounya` to `kounye a`.
- **`kisa` and `mtap` handling** ([#20](https://github.com/AyitiDev/kreyolib/pull/20)):
  - `tag()` now labels the interrogative `kisa` as `PRON` instead of `ADV`.
  - `expand_contractions()` and `tag()` now expand the fused `mtap` form (`m` + `t` + `ap`) into `mwen te ap`.

## [0.5.0] - 2026-10-10

### Added

- **Fused Future Contractions** ([#18](https://github.com/AyitiDev/kreyolib/pull/18)):
  - `expand_contractions()` now expands fused pronoun + future-marker forms (`ma`, `na`, `wa`, `ya`) into a separate pronoun and the future marker `a`, e.g. *na fè sa pita* to *nou a fè sa pita*.
  - `tag()` now splits fused future forms into a `PRON` + `AUX` pair (`Ma` to `Mwen`/`a`), preserving sentence-initial capitalization.

### Fixed

- **Retrained POS tagger model** ([#19](https://github.com/AyitiDev/kreyolib/pull/19)): Regenerated `pos_tagger.joblib` so the training recipe no longer folds the Adolphe dev split into training (corpus drops from 3,014 to 2,749 sentences), and the artifact now saves under the filename the package loads. Accuracy is 98.44% on the Autogramm test split, and the relativizer `ki` now tags as `SCONJ`.

## [0.4.1] - 2026-09-30

### Fixed

- **Subpackages and BPE model files missing from built distributions** ([#16](https://github.com/AyitiDev/kreyolib/pull/16)):
  - `[tool.setuptools] packages` named only the top-level `"kreyolib"`, so wheels and sdists shipped `kreyolib/__init__.py` and the bundled `tagger/data` files but none of the subpackages.
  - the BPEmb `.model` and `.bin` files were excluded by `MANIFEST.in`, which matched only `*.txt`, `*.csv`, and `*.joblib`. Added explicit rules for both extensions.

## [0.4.0] - 2026-09-29

### Added

- **Subword (BPE) Tokenization** ([#14](https://github.com/AyitiDev/kreyolib/pull/14)): Added `bpe_tokenize()` to `kreyolib.tokenize.bpe`, returning subword `tokens`, their `ids`, and matching pre-trained `embeddings` as a `float32` array shaped `(seq_len, dim)`. Bundles the [BPEmb](https://bpemb.h-its.org/ht/) Haitian Creole model (`ht.wiki.bpe.vs5000`, 5,000 pieces, 100-dim vectors) so nothing is downloaded at runtime. Requires the new `bpe` extra, which brings in `numpy` and `sentencepiece`.
- **Sample Sentence Corpus** ([#15](https://github.com/AyitiDev/kreyolib/pull/15)): Added `SAMPLE_SENTENCES`, 1,000 Haitian Creole sentences sampled from the CMU newswire corpus with a fixed seed, for use as test data and fixtures. Exported from `kreyolib.corpus`.

### Fixed

- **`yon` (indefinite article) in number text** ([#10](https://github.com/AyitiDev/kreyolib/pull/10)): `text_to_num()` now skips the word **`yon`** ("a/an/one") when it appears as an article in number expressions, so inputs like *yon milyon* are parsed as 1,000,000 instead of raising `ValueError`.

## [0.3.0] - 2026-09-13

### Added

- **Date & Time Conversion** ([#8](https://github.com/AyitiDev/kreyolib/pull/8)): Added `datetime_to_text()` and `text_to_datetime()` for converting between Haitian Creole date/time expressions and Python datetime objects. Supports absolute and relative parsing with deterministic reference time.
- **Strict Number Conversion** ([#9](https://github.com/AyitiDev/kreyolib/pull/9)): Added a `fuzzy` flag to `text_to_num()` to control fuzzy spelling matching. When `fuzzy=False`, only exact vocabulary words are accepted; misspellings raise a `ValueError`.

---

## [0.2.0] - 2026-08-29

### Added

- **Sentence Tokenization** ([#4](https://github.com/AyitiDev/kreyolib/pull/4)): Added `sent_tokenize()` to split text into sentences, powered by [yasbd-lib](https://github.com/speedyk-005/yasbd-lib) with Haitian Creole rules extended with French abbreviations and sentence starters.
- **Word Tokenization** ([#5](https://github.com/AyitiDev/kreyolib/pull/5)): Added `word_tokenize()` to split text into word-level tokens while preserving abbreviations, hashtags, mentions, and URLs.
- **Number Conversion** ([#6](https://github.com/AyitiDev/kreyolib/pull/6)): Added `num_to_text()` and `text_to_num()` for converting between Kreyòl number words and integers/decimals, with cardinal, ordinal, and negative support.
- **Alphabet Constants** ([#7](https://github.com/AyitiDev/kreyolib/pull/7)): Added the Haitian Creole alphabet as frozen sets at the package root (`ORAL_VOWELS`, `NASAL_VOWELS`, `CONSONANTS`, `SEMI_VOWELS`, `ALPHABET`).

---

## [0.1.0] - 2026-08-22

Initial release.

### Added

- **Text Standardization & Modernization**: Added rule-based orthography normalization to clean up chat slang, historical variants, and automatic article corrections.
- **Contraction Expansion**: Implemented automatic clitic and contraction expansion to convert conversational forms into full standalone tokens.
- **Diacritics Removal**: Added utility support to strip accent marks for legacy systems and search index normalization.
- **POS Tagging Engine**: Built a specialized Part-of-Speech tagging pipeline trained on Universal Dependencies treebanks (Autogramm and Adolphe).
