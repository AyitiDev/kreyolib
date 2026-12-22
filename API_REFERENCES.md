# Table of Contents

* [kreyolib](#kreyolib)
* [kreyolib.\_debug](#kreyolib._debug)
  * [print\_rich\_diff](#kreyolib._debug.print_rich_diff)
* [kreyolib.\_fuzzy](#kreyolib._fuzzy)
  * [fuzz\_find](#kreyolib._fuzzy.fuzz_find)
* [kreyolib.\_lazy](#kreyolib._lazy)
  * [lazy\_import](#kreyolib._lazy.lazy_import)
* [kreyolib.convert](#kreyolib.convert)
* [kreyolib.convert.\_datetime\_vocab](#kreyolib.convert._datetime_vocab)
* [kreyolib.convert.\_num\_vocab](#kreyolib.convert._num_vocab)
* [kreyolib.convert.datetime\_to\_text](#kreyolib.convert.datetime_to_text)
  * [datetime\_to\_text](#kreyolib.convert.datetime_to_text.datetime_to_text)
* [kreyolib.convert.num\_to\_text](#kreyolib.convert.num_to_text)
  * [num\_to\_text](#kreyolib.convert.num_to_text.num_to_text)
* [kreyolib.convert.text\_to\_datetime](#kreyolib.convert.text_to_datetime)
  * [ConversionGrammar](#kreyolib.convert.text_to_datetime.ConversionGrammar)
  * [TextToDateTime](#kreyolib.convert.text_to_datetime.TextToDateTime)
    * [\_\_init\_\_](#kreyolib.convert.text_to_datetime.TextToDateTime.__init__)
    * [translate](#kreyolib.convert.text_to_datetime.TextToDateTime.translate)
  * [text\_to\_datetime](#kreyolib.convert.text_to_datetime.text_to_datetime)
* [kreyolib.convert.text\_to\_num](#kreyolib.convert.text_to_num)
  * [text\_to\_num](#kreyolib.convert.text_to_num.text_to_num)
* [kreyolib.corpus](#kreyolib.corpus)
* [kreyolib.corpus.chat\_abbrvs](#kreyolib.corpus.chat_abbrvs)
* [kreyolib.corpus.sample\_sentences](#kreyolib.corpus.sample_sentences)
* [kreyolib.corpus.stop\_words](#kreyolib.corpus.stop_words)
* [kreyolib.normalize](#kreyolib.normalize)
* [kreyolib.normalize.contractions](#kreyolib.normalize.contractions)
  * [expand\_contractions](#kreyolib.normalize.contractions.expand_contractions)
* [kreyolib.normalize.diacritics](#kreyolib.normalize.diacritics)
  * [strip\_diacritics](#kreyolib.normalize.diacritics.strip_diacritics)
* [kreyolib.normalize.orthography](#kreyolib.normalize.orthography)
  * [standardize\_text](#kreyolib.normalize.orthography.standardize_text)
* [kreyolib.phonetics](#kreyolib.phonetics)
* [kreyolib.phonetics.ipa](#kreyolib.phonetics.ipa)
  * [word\_to\_ipa](#kreyolib.phonetics.ipa.word_to_ipa)
* [kreyolib.phonetics.syllable](#kreyolib.phonetics.syllable)
  * [syllabify](#kreyolib.phonetics.syllable.syllabify)
* [kreyolib.tagger](#kreyolib.tagger)
* [kreyolib.tagger.pos](#kreyolib.tagger.pos)
  * [tag](#kreyolib.tagger.pos.tag)
* [kreyolib.tokenize](#kreyolib.tokenize)
* [kreyolib.tokenize.\_hybrid\_ht\_rules](#kreyolib.tokenize._hybrid_ht_rules)
  * [HybridHtRules](#kreyolib.tokenize._hybrid_ht_rules.HybridHtRules)
* [kreyolib.tokenize.bpe](#kreyolib.tokenize.bpe)
* [kreyolib.tokenize.bpe.bpe](#kreyolib.tokenize.bpe.bpe)
  * [bpe\_tokenize](#kreyolib.tokenize.bpe.bpe.bpe_tokenize)
* [kreyolib.tokenize.sentence](#kreyolib.tokenize.sentence)
  * [sent\_tokenize](#kreyolib.tokenize.sentence.sent_tokenize)
* [kreyolib.tokenize.word](#kreyolib.tokenize.word)
  * [word\_tokenize](#kreyolib.tokenize.word.word_tokenize)

<a id="kreyolib"></a>

# kreyolib

<a id="kreyolib._debug"></a>

# kreyolib.\_debug

<a id="kreyolib._debug.print_rich_diff"></a>

#### print\_rich\_diff

```python
def print_rich_diff(text1: str, text2: str) -> None
```

Renders a colorized diff of two strings using ANSI escape codes.

<a id="kreyolib._fuzzy"></a>

# kreyolib.\_fuzzy

<a id="kreyolib._fuzzy.fuzz_find"></a>

#### fuzz\_find

```python
def fuzz_find(token: str,
              tokens: list[str],
              min_score: float = 0.82) -> str | None
```

Return the token most similar to the input, or None below min_score.

<a id="kreyolib._lazy"></a>

# kreyolib.\_lazy

Shared lazy attribute loading for subpackage `__init__.py` files.

<a id="kreyolib._lazy.lazy_import"></a>

#### lazy\_import

```python
def lazy_import(package_name: str, submodules: dict[str, list[str]])
```

Create a `__getattr__` that loads subpackage modules on first use.

<a id="kreyolib.convert"></a>

# kreyolib.convert

<a id="kreyolib.convert._datetime_vocab"></a>

# kreyolib.convert.\_datetime\_vocab

<a id="kreyolib.convert._num_vocab"></a>

# kreyolib.convert.\_num\_vocab

<a id="kreyolib.convert.datetime_to_text"></a>

# kreyolib.convert.datetime\_to\_text

<a id="kreyolib.convert.datetime_to_text.datetime_to_text"></a>

#### datetime\_to\_text

```python
def datetime_to_text(dt: datetime | timedelta,
                     *,
                     relative: bool = False,
                     max_relative_units: int = 3,
                     _ref: datetime | None = None) -> str
```

Convert a datetime to Haitian Creole text.

**Arguments**:

- `dt` - Datetime or timedelta object to convert.
- `relative` - Whether to convert the datetime to a relative
  time expression.
- `max_relative_units` - Maximum number of non-zero units to
  include in the relative expression.
- `_ref` - Internal param to allow deterministic testing.
  

**Returns**:

  A Haitian Creole date, time, or relative-time expression.

<a id="kreyolib.convert.num_to_text"></a>

# kreyolib.convert.num\_to\_text

<a id="kreyolib.convert.num_to_text.num_to_text"></a>

#### num\_to\_text

```python
def num_to_text(input_num: int, *, ordinal: bool = False) -> str
```

Convert an integer into its Kreyòl word representation.

Uses a greedy decomposition over the magnitude map (units up to
trilya = 10**21) and recursively converts the count of each magnitude.
Powers of a thousand (mil, milyon, ...) are prefixed with "yon" when the
count is one (e.g. 1_000_000 -> "yon milyon").

**Arguments**:

- `input_num` - The integer to convert.
- `ordinal` - If True, return the ordinal form (e.g. "premye",
  "dezyèm") instead of the cardinal form.
  

**Returns**:

  The Kreyòl word form of the number.
  

**Raises**:

- `ValueError` - If input_num is greater than or equal to 10**24, or if
  ordinal is True and input_num is less than 1.

<a id="kreyolib.convert.text_to_datetime"></a>

# kreyolib.convert.text\_to\_datetime

<a id="kreyolib.convert.text_to_datetime.ConversionGrammar"></a>

## ConversionGrammar Objects

```python
class ConversionGrammar(Grammar)
```

Pyleri grammar for Haitian Creole date and time expressions.

The grammar recognizes calendar dates, relative durations, relative
units, and relative weekdays.

<a id="kreyolib.convert.text_to_datetime.TextToDateTime"></a>

## TextToDateTime Objects

```python
class TextToDateTime()
```

<a id="kreyolib.convert.text_to_datetime.TextToDateTime.__init__"></a>

#### \_\_init\_\_

```python
def __init__()
```

Initialize the converter and its parser error mappings.

<a id="kreyolib.convert.text_to_datetime.TextToDateTime.translate"></a>

#### translate

```python
def translate(text: str, ref: datetime | None) -> datetime
```

Parse a Haitian Creole date expression into a datetime.

<a id="kreyolib.convert.text_to_datetime.text_to_datetime"></a>

#### text\_to\_datetime

```python
def text_to_datetime(text: str,
                     *,
                     fuzzy: bool = True,
                     _ref: datetime | None = None) -> datetime
```

Parse date-like text into a datetime object.

SupportedExpressions:
Standard numeric datetimes:
- "2026-01-08 22:33"

Absolute dates:
- Day, month, and year: "1 janvye 2019"
- Abbreviated months: "2 fevr 2014"
- Day of the week with a date: "samdi 1 janvye 2019"

Relative dates:
- Current time: "kounye a", "kounyea", "kounya"
- Relative days: "demen", "apre demen"
- Previous or next periods: "semèn pase",
"semèn pwochèn", "mwa kap vini a"
- Current periods: "semèn sa", ane sa a"
- Previous or next weekdays: "madi pase",
"jedi pase"

Relative durations:
- Past durations: "sa gen 5 jou" or "mwens sis minit"
- Multiple past durations: "sa gen 5 jou, kat semèn"

Time expressions:
- Numeric hours: "10h", "15è"
- Lexical hours: "dizè"
- Hour and minute expressions: "15è eka", "3è edmi"
- Time expressions can be combined with date expressions:
"demen a 15è eka", "jedi pase a 3è edmi",
"semèn pwochèn a 10h", "demen a dizè".

**Arguments**:

- `text` - Text containing a date, relative date, duration, or timestamp.
- `fuzzy` - If True (default), accept small spelling variations by
  fuzzy-matching tokens against known date words.
- `_ref` - Internal reference datetime used for resolving relative
  expressions and deterministic testing.
  

**Returns**:

  A datetime object parsed from the input text.
  

**Raises**:

- `ValueError` - If the text cannot be parsed as a datetime.

<a id="kreyolib.convert.text_to_num"></a>

# kreyolib.convert.text\_to\_num

<a id="kreyolib.convert.text_to_num.text_to_num"></a>

#### text\_to\_num

```python
def text_to_num(text: str, *, fuzzy: bool = True) -> int | float
```

Converts Haitian Creole number text into an integer or float.

**Arguments**:

- `text` - Number written as Haitian Creole words. When ``fuzzy`` is
  enabled, minor spelling variations are accepted through fuzzy
  matching.
- `fuzzy` - If True (default), accept tokens whose closest vocabulary
  match exceeds the confidence threshold. If False, only exact
  vocabulary words are accepted.
  

**Returns**:

  The integer or float represented by the input text.
  

**Raises**:

- `ValueError` - Raised if:
  - Unrecognized number word
  - A token's best fuzzy match does not exceed the
  required confidence threshold.
  - If "mwens" appears other than at the start
  - More than one decimal separator is present
  - consecutive identical word is found
  - Large scales are not in strictly descending order
  - "san" appears more than once in the same number group

<a id="kreyolib.corpus"></a>

# kreyolib.corpus

<a id="kreyolib.corpus.chat_abbrvs"></a>

# kreyolib.corpus.chat\_abbrvs

<a id="kreyolib.corpus.sample_sentences"></a>

# kreyolib.corpus.sample\_sentences

A sample of Haitian Creole sentences for testing and experimentation.

Generated by scripts/build_sent_corpus.py. Do not edit by hand.

Source: MIT-Haiti Corpus (CreoleVal),
https://github.com/hclent/CreoleVal/blob/main/nlg/mit_haiti
Raw data: https://raw.githubusercontent.com/hclent/CreoleVal/main/nlg/mit_haiti/data/ht_monolingual.txt

The sentences are a modified derivative of the source corpus. The
source and license notice is reproduced below.

License Notice:

MIT-Haiti Corpus, sourced from educational materials by Platfòm MIT-Ayiti
and distributed through CreoleVal (https://github.com/hclent/CreoleVal).

Licensed under CC 4.0:
https://creativecommons.org/licenses/

Changes: lines were repaired with ftfy, filtered to prose-like lines,
deduplicated, shuffled with seed 42, and truncated to 1,000 sentences.

<a id="kreyolib.corpus.stop_words"></a>

# kreyolib.corpus.stop\_words

<a id="kreyolib.normalize"></a>

# kreyolib.normalize

<a id="kreyolib.normalize.contractions"></a>

# kreyolib.normalize.contractions

<a id="kreyolib.normalize.contractions.expand_contractions"></a>

#### expand\_contractions

```python
def expand_contractions(text: str) -> str
```

Expands short clitics or contractions found in the text

**Arguments**:

- `text` - The input string containing clitics/contractions.
  

**Returns**:

  The text with contractions expanded to full words.

<a id="kreyolib.normalize.diacritics"></a>

# kreyolib.normalize.diacritics

<a id="kreyolib.normalize.diacritics.strip_diacritics"></a>

#### strip\_diacritics

```python
def strip_diacritics(text: str) -> str
```

Removes diacritic marks entirely (è -> e, ò -> o).

<a id="kreyolib.normalize.orthography"></a>

# kreyolib.normalize.orthography

<a id="kreyolib.normalize.orthography.standardize_text"></a>

#### standardize\_text

```python
def standardize_text(text: str, *, aggressive: bool = False) -> str
```

Standardizes input text.

Applies a series of normalization steps including fix mojibakes,
contraction standardization, chat abbreviation expansion,
orthography modernization, and article correction and more.

**Arguments**:

- `text` - The input text to process.
- `aggressive` - Whether to make the deeper but more fragile.
  This is useful if you are parsing really old Haitian creole.
  For example the version in Chant d'esperance Creole'
  

**Returns**:

  The processed text.
  

**Notes**:

  Newlines are not preserved; expects a single-paragraph format.

<a id="kreyolib.phonetics"></a>

# kreyolib.phonetics

<a id="kreyolib.phonetics.ipa"></a>

# kreyolib.phonetics.ipa

<a id="kreyolib.phonetics.ipa.word_to_ipa"></a>

#### word\_to\_ipa

```python
def word_to_ipa(word: str, delimiter: str = ".") -> str
```

Syllabifies a word and converts it into a syllabified IPA string.

**Arguments**:

- `word` - The input word.
- `delimiter` - The character separating syllables in the output (default is '.').
  

**Returns**:

- `str` - The IPA representation with syllable boundaries.

<a id="kreyolib.phonetics.syllable"></a>

# kreyolib.phonetics.syllable

<a id="kreyolib.phonetics.syllable.syllabify"></a>

#### syllabify

```python
def syllabify(word: str) -> list[str]
```

Syllabifies a given word into a list of syllable strings using rules.

**Arguments**:

- `word` - The input word to be syllabified.
  

**Returns**:

  A list containing the segmented syllable chunks.

<a id="kreyolib.tagger"></a>

# kreyolib.tagger

<a id="kreyolib.tagger.pos"></a>

# kreyolib.tagger.pos

<a id="kreyolib.tagger.pos.tag"></a>

#### tag

```python
def tag(inputs: str | list[str],
        *,
        contractions_split: bool = True) -> list[tuple[str, str]]
```

Tag a string or a list of tokens with their respective POS classes.

**Arguments**:

- `inputs` - Raw text string to be tokenized or an already tokenized list of strings.
- `contractions_split` - If True (default), split clitic contractions such as
  "map" into "m" "ap". If False, keep the input token boundaries so the
  output has a 1-to-1 match with the input tokens.
  

**Returns**:

  A list of tuples containing each token and its corresponding part-of-speech tag.

<a id="kreyolib.tokenize"></a>

# kreyolib.tokenize

<a id="kreyolib.tokenize._hybrid_ht_rules"></a>

# kreyolib.tokenize.\_hybrid\_ht\_rules

<a id="kreyolib.tokenize._hybrid_ht_rules.HybridHtRules"></a>

## HybridHtRules Objects

```python
class HybridHtRules(HtRules)
```

Extend the base Haitian rules with some French awareness abbreviations.

<a id="kreyolib.tokenize.bpe"></a>

# kreyolib.tokenize.bpe

<a id="kreyolib.tokenize.bpe.bpe"></a>

# kreyolib.tokenize.bpe.bpe

<a id="kreyolib.tokenize.bpe.bpe.bpe_tokenize"></a>

#### bpe\_tokenize

```python
def bpe_tokenize(text: str, *, lowercase: bool = True) -> dict[str, Any]
```

Tokenizes input text and retrieves corresponding subword embeddings.

**Arguments**:

- `text` - Input string to tokenize.
- `lowercase` - Whether to convert text to lowercase before tokenization.
  Defaults to True.
  

**Returns**:

  A dictionary containing:
  - "tokens": List of subword string tokens.
  - "ids": List of integer token IDs.
  - "embeddings": Array of shape `(seq_len, dim)` containing
  subword embeddings.

<a id="kreyolib.tokenize.sentence"></a>

# kreyolib.tokenize.sentence

<a id="kreyolib.tokenize.sentence.sent_tokenize"></a>

#### sent\_tokenize

```python
def sent_tokenize(text: str,
                  *,
                  preserve_whitespace: bool = False) -> list[str]
```

Split text into sentences.

**Arguments**:

- `text` - The text to tokenize into sentences.
- `preserve_whitespace` - If ``False`` (default), strip leading and
  trailing whitespace from each sentence.
  

**Returns**:

  A list of sentences.

<a id="kreyolib.tokenize.word"></a>

# kreyolib.tokenize.word

<a id="kreyolib.tokenize.word.word_tokenize"></a>

#### word\_tokenize

```python
def word_tokenize(text: str) -> list[str]
```

Split text into word-level tokens.

Tokenizes text while respecting context for hashtags, URLs, and emails.

**Arguments**:

- `text` - The text to tokenize.
  

**Returns**:

  A list of word tokens.

