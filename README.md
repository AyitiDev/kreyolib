<div align="center">
  <img src="https://raw.githubusercontent.com/AyitiDev/kreyolib/main/kreyolib_logo.png" alt="Kreyolib Logo" width="625"/>
  <p><i>"Kreyòl merite zouti tou · Kreyòl deserves tools too"</i></p>
</div>

[![Python Version](https://img.shields.io/badge/Python-3.10%20--%203.14-blue)](https://www.python.org/downloads/)
[![PyPI](https://img.shields.io/pypi/v/kreyolib?kill_cache=1)](https://pypi.org/project/kreyolib)
[![Coverage Status](https://coveralls.io/repos/github/AyitiDev/kreyolib/badge.svg?branch=main&kill_cache=2)](https://coveralls.io/github/AyitiDev/kreyolib?branch=main)
[![Stability](https://img.shields.io/badge/stability-alpha-red)](https://github.com/AyitiDev/kreyolib)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](https://github.com/AyitiDev/kreyolib/actions)
[![lint](https://github.com/AyitiDev/kreyolib/actions/workflows/lint.yml/badge.svg)](https://github.com/AyitiDev/kreyolib/actions/workflows/lint.yml)
[![CodeFactor](https://www.codefactor.io/repository/github/ayitidev/kreyolib/badge)](https://www.codefactor.io/repository/github/ayitidev/kreyolib)
[![License: BSD 3-Clause](https://img.shields.io/badge/License-BSD_3--Clause-blue.svg)](https://opensource.org/licenses/BSD-3-Clause)
[![Maintainer](https://img.shields.io/badge/Maintained%20by-AyitiDev-0052B4.svg)](https://github.com/AyitiDev)
[![Open Source Love](https://badges.frapsoft.com/os/v2/open-source.svg?v=103)](https://badges.frapsoft.com/os/v2/open-source.svg)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> If you like this project, a star ⭐️ would mean a lot :)

---

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->
**Table of Contents**  *generated with [DocToc](https://github.com/thlorenz/doctoc)*

- [Overview / Apèsi](#overview--ap%C3%A8si)
- [Installation / Enstalasyon](#installation--enstalasyon)
- [Usage / Itilizasyon](#usage--itilizasyon)
  - [Alphabet / Alfabèt](#alphabet--alfab%C3%A8t)
  - [Normalization](#normalization)
    - [Orthography (API)](#orthography-api)
    - [Contractions (API)](#contractions-api)
    - [Diacritics (API)](#diacritics-api)
  - [Tokenization](#tokenization)
    - [Sentence Splitter (API)](#sentence-splitter-api)
    - [Word Tokenizer (API)](#word-tokenizer-api)
    - [BPE Tokenizer (API)](#bpe-tokenizer-api)
  - [Conversion](#conversion)
    - [Number to Text (API)](#number-to-text-api)
    - [Text to Number (API)](#text-to-number-api)
    - [Datetime to Text (API)](#datetime-to-text-api)
    - [Text to Datetime (API)](#text-to-datetime-api)
  - [Phonetics](#phonetics)
    - [Syllabification (API)](#syllabification-api)
    - [IPA Transcription (API)](#ipa-transcription-api)
- [Corpus & Data](#corpus--data)
  - [Stop Words (API)](#stop-words-api)
  - [Chat Abbreviations (API)](#chat-abbreviations-api)
  - [Sample Sentences (API)](#sample-sentences-api)
- [Advanced Models & Intelligence](#advanced-models--intelligence)
  - [POS Tagger (API)](#pos-tagger-api)
- [Roadmap & Progress / Plan Travay](#roadmap--progress--plan-travay)
  - [How People Can Contribute](#how-people-can-contribute)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->

---

## Overview / Apèsi

Haitian Creole is spoken by millions of people, but it still lacks many of the language resources and tools available for larger languages. This project aims to build an open-source Ayiti NLP ecosystem focused on creating useful Natural Language Processing tools for Haitian Creole.

Most NLP progress has focused on high-resource languages, while Haitian Creole remains underrepresented. Creating better tools for Haitian Creole can help preserve the language, improve accessibility, and allow more Haitian developers and researchers to build AI applications.

---

## Installation / Enstalasyon

```bash
pip install kreyolib -U

# If you are going to do text_to_datetime
pip install kreyolib[datetime] -U

# If you are going to do BPE tokenization
pip install kreyolib[bpe] -U
```

`bpe` pulls in `numpy` and `sentencepiece`, which the rest of the library does not need. It is only required for `kreyolib.tokenize.bpe`.

---

## Usage / Itilizasyon

### Alphabet / Alfabèt

The package exposes the full Haitian Creole alphabet as frozen sets for phonology and tokenization work:

```python
from kreyolib import (
    ORAL_VOWELS,
    NASAL_VOWELS,
    CONSONANTS,
    SEMI_VOWELS,
    ALPHABET,
)

ORAL_VOWELS  # frozenset({'a', 'e', 'è', 'i', 'o', 'ò', 'ou'})
NASAL_VOWELS  # frozenset({'an', 'en', 'on', 'oun', 'in'})
CONSONANTS  # frozenset({'b', 'ch', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'ng', 'p', 'r', 's', 't', 'v', 'z'})
SEMI_VOWELS  # frozenset({'w', 'y', 'ui'})
ALPHABET  # Combines all
```

### Normalization

#### Orthography ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibnormalizeorthographystandardize_text))

Standardizes chat slang, archaic spellings, clitics, and article usage into modern IPN orthography.

```python
from kreyolib.normalize.orthography import standardize_text

standardize_text("Bjr! Mw tap tann ou sou ban an, svp cheri ou knn c fèt mwen jodi a.")
# Bonjou! Mwen tap tann ou sou ban an, silvouplè cheri ou konn se fèt mwen jodi a.

standardize_text("Mwen chita sou ban a. Mwen ap manje bannann la ki te sou tab lan.")
# Mwen chita sou ban an. Mwen ap manje bannann nan ki te sou tab la.

standardize_text("mwen renmen bondye")
# Mwen renmen Bondye

standardize_text("Jodiya ak kounya")
# Jodi a ak kounye a
```

With `aggressive=True`, older historical variations and non-standard spellings are folded in as well:

```python
standardize_text("Nan lé monn mouin té pèdu nan péché; Min Jézu té sové-m.", aggressive=True)
# Nan le mond mwen te pèdi nan peche; Men Jezi te sovem.
```

#### Contractions ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibnormalizecontractionsexpand_contractions))

Expands colloquial clitics (`m'ap`, `y'ap`, `n'`, `na`, ...) into formal standalone words.

```python
from kreyolib.normalize.contractions import expand_contractions

expand_contractions("M'ap ale nan lakou w la paske yap tann nou. na travay anpil.")
# Mwen ap ale nan lakou ou la paske yo ap tann nou. nou a travay anpil.
```

#### Diacritics ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibnormalizediacriticsstrip_diacritics))

Removes accent marks — useful for search indexes or legacy systems that expect plain ASCII.

```python
from kreyolib.normalize.diacritics import strip_diacritics

strip_diacritics("Abèy yo ap vole sou òganizasyon an lè yo ale nan fèt la.")
# Abey yo ap vole sou oganizasyon an le yo ale nan fet la.
```

### Tokenization

#### Sentence Splitter ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibtokenizesentencesent_tokenize))

Splits text into sentences, respecting abbreviations, quotes, and parenthesized boundaries. Powered by [yasbd-lib](https://github.com/speedyk-005/yasbd-lib/), with Haitian Creole rules extended with French abbreviations and sentence starters.

```python
from kreyolib.tokenize.sentence import sent_tokenize

sent_tokenize("Alo mond. Koman ou ye? Mwen byen.")
# ['Alo mond.', 'Koman ou ye?', 'Mwen byen.']

sent_tokenize(
    'M. Dupont est un professeur. Li travay nan lekòl la. Li di: "Mwen pral vini demen." Apre sa, li ale.'
)
# ['M. Dupont est un professeur.', 'Li travay nan lekòl la.', 'Li di: "Mwen pral vini demen."', 'Apre sa, li ale.']
```

#### Word Tokenizer ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibtokenizewordword_tokenize))

Splits text into word-level tokens while preserving abbreviations, hashtags, mentions, and URLs.

```python
from kreyolib.tokenize.word import word_tokenize

word_tokenize("Dr. Jean-Louis t'ap travay U.S.A nan Yahoo!")
# ['Dr.', 'Jean-Louis', 't', "'", 'ap', 'travay', 'U.S.A', 'nan', 'Yahoo!']

word_tokenize("@Jhon Sak genla? ##myboy")
# ['@Jhon', 'Sak', 'genla', '?', '##myboy']

word_tokenize("www.google.com avèk Jhon@gmail.com.")
# ['www.google.com', 'avèk', 'Jhon', '@gmail.com', '.']
```

#### BPE Tokenizer ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibtokenizebpebpebp_tokenize))

Returns subword tokens, their IDs, and matching subword embeddings, which is useful for subword-level NLP tasks such as language modeling or sequence tagging on Haitian Creole text. Built on the [BPEmb Haitian Creole model](https://bpemb.h-its.org/ht/) (5k-piece vocab, 100 dim vectors). See the [BPE Source Code](https://github.com/AyitiDev/kreyolib/tree/main/src/kreyolib/tokenize/bpe) for details.

Requires the optional `bpe` extra (`pip install kreyolib[bpe]`), which brings in `numpy` and `sentencepiece`. The SentencePiece model and its 100-dimensional Word2Vec vectors ship with the package, so no download happens at runtime.

```python
from kreyolib.tokenize.bpe import bpe_tokenize

result = bpe_tokenize("Mwen ap travay nan jaden an.")

result["tokens"]
# ['▁mwen', '▁ap', '▁travay', '▁nan', '▁jaden', '▁an', '.']

result["ids"]
# [1194, 438, 976, 31, 3863, 44, 4962]

result["embeddings"].shape
# (7, 100)
```

Set `lowercase=False` to preserve the original casing during tokenization.

```python
bpe_tokenize("Mwen", lowercase=False)["tokens"]
# ['▁', 'M', 'wen']
```

### Conversion

#### Number to Text ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibconvertnum_to_textnum_to_text))

Converts an integer or decimal into its Kreyòl word form. It also supports negative numbers and ordinal numbers.

```python
from kreyolib.convert.num_to_text import num_to_text

print(num_to_text(223))
# 'de san venntwa'

print(num_to_text(1_000_000))
# 'yon milyon'

print(num_to_text(12.4))
# 'douz pwen kat'

print(num_to_text(-5))
# 'mwens senk'

print(num_to_text(400_034))
# 'kat san mil trannkat'

print(num_to_text(0.17))
# 'zewo pwen disèt'

print(num_to_text(0.014))
# 'zewo pwen zewo katòz'

print(num_to_text(42, ordinal=True))
# 'san vennkatryèm'

print(num_to_text(124, ordinal=True))
# 'karanndezyèm'
```

#### Text to Number ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibconverttext_to_numtext_to_num))

Converts Kreyòl number words back into an integer or float. The converter supports negative numbers, decimals, and larger scales (mil, milyon...). By default, minor spelling variations are tolerated through fuzzy matching; pass `fuzzy=False` to require exact words only.

```python
from kreyolib.convert.text_to_num import text_to_num

print(text_to_num("de san venntwa"))
# 223

print(text_to_num("yon milyon san uit"))
# 1000108

print(text_to_num("douz pwen kat"))
# 12.4

print(text_to_num("mwens de san"))
# -200

print(text_to_num("de mil de san"))
# 200200

print(text_to_num("de san de mil"))
# 202000

print(text_to_num("zewo pwen zewo uit"))
# 0.08

print(text_to_num("de san", fuzzy=False))
# 200 (exact words only)

try:
    text_to_num("de sann", fuzzy=False)  # "sann" is not an exact word
except ValueError:
    print("rejected (fuzzy matching disabled)")
```

#### Datetime to Text ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibconvertdatetime_to_textdatetime_to_text))

Converts a `datetime` or `timedelta` into Kreyòl date, time, or relative-time text.

> [!NOTE]
> Relative datetime outputs depend on the current time, so results may vary depending on when the function is called.
> These were run with datetime(2026, 1, 1) reference

```python
from datetime import datetime, timedelta

from kreyolib.convert.datetime_to_text import datetime_to_text

print(datetime_to_text(datetime(2026, 9, 4)))
# 'vandredi 4 septanm 2026'

print(datetime_to_text(datetime(2023, 12, 3, 15, 30, 42)))
# 'dimanch 3 desanm 2023, 15:30:42'

print(datetime_to_text(-timedelta(weeks=4, days=8), relative=True))
# 'sa gen 1 mwa e 6 jou'

print(datetime_to_text(timedelta(weeks=12, days=7, hours=35), relative=True))
# 'nan 3 mwa, 5 jou e 11 èdtan'
```

Relative conversion can express a duration from the current time.

```python
print(datetime_to_text(timedelta(hours=5), relative=True))
# 'jodi a, nan 5 èdtan'
```

#### Text to Datetime ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibconverttext_to_datetimetext_to_datetime))

Parses Kreyòl date and time expressions into a `datetime` object. It supports numeric timestamps, absolute dates, relative dates, relative durations, weekdays, periods, and common time expressions. By default, minor spelling variations in date words are corrected through fuzzy matching; pass `fuzzy=False` to require exact words only.

```python
print(text_to_datetime("samddi 1 janvye 2019"))
# datetime(2019, 1, 1, 0, 0)

try:
    text_to_datetime("samddi 1 janvye 2019", fuzzy=False)
except ValueError:
    print("rejected (fuzzy matching disabled)")
```

> [!NOTE]
> Relative expressions are resolved against the current time, so their resulting `datetime` may vary depending on when the function is called.
> Those were ran against datetime(2026, 1, 1) reference.

```python
from kreyolib.convert.text_to_datetime import text_to_datetime

print(text_to_datetime("2026-01-08 22:33"))
# datetime(2026, 1, 8, 22, 33)

print(text_to_datetime("samdi 1 janvye 2019"))
# datetime(2019, 1, 1)

print(text_to_datetime("demen"))
# datetime(2026, 1, 2)

print(text_to_datetime("semèn pwochèn a 10h"))
# datetime(2026, 1, 8, 10, 0)

print(text_to_datetime("demen a dizè"))
# datetime(2026, 1, 2, 10, 0)
```

The expressions `kounye a`, `kounyea`, and `kounya` mean "now" and return the current datetime.

Relative expressions can describe durations, previous, current, or upcoming periods, and weekdays.

```python
print(text_to_datetime("sa gen yon ane"))
# datetime(2025, 1, 1)

print(text_to_datetime("mwens sis minit"))
# datetime(2025, 12, 31, 23, 54)

print(text_to_datetime("sa gen 5 jou, kat semèn"))
# datetime(2025, 11, 29)

print(text_to_datetime("semèn pase"))
# datetime(2025, 12, 25)

print(text_to_datetime("madi pase"))
# datetime(2025, 12, 31)

print(text_to_datetime("mwa kap vini a"))
# datetime(2026, 2, 1)

print(text_to_datetime("ane sa a"))
# datetime(2026, 1, 1)
```

Time expressions can be combined with relative or absolute date expressions.

```python
print(text_to_datetime("avan yè a 10:45"))
# datetime(2025, 12, 30, 10, 45)

print(text_to_datetime("apre demen a 15è eka"))
# datetime(2026, 1, 3, 15, 15)

print(text_to_datetime("jedi pase a 3è edmi"))
# datetime(2025, 12, 26, 3, 30)

print(text_to_datetime("jedi pwochèn"))
# datetime(2026, 1, 8)
```

### Phonetics

#### Syllabification ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibphoneticssyllablesyllabify))

Splits a word into CV syllables, handling nasal vowels, semivowels, and clusters like `ch`, `ng`, `pw`, `zy`, etc.

```python
from kreyolib.phonetics.syllable import syllabify

syllabify("bannann")
# ['ban', 'nann']

syllabify("prepare")
# ['pre', 'pa', 're']

syllabify("televizyon")
# ['te', 'le', 'vi', 'zyon']

syllabify("anviwonman")
# ['an', 'vi', 'won', 'man']

syllabify("uitè")
# ['ui', 'tè']
```

#### IPA Transcription ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibphoneticsipaword_to_ipa))

Syllabifies a word and converts it to IPA, joined with `.` boundaries by default (pass `delimiter` to change it).

```python
from kreyolib.phonetics.ipa import word_to_ipa

word_to_ipa("achte")
# 'aʃ.te'

word_to_ipa("konprann")
# 'kõ.prãn'

word_to_ipa("anviwonman")
# 'ã.vi.wõ.mã'
```

---

## Corpus & Data

Language data bundled with kreyolib, importable from `kreyolib.corpus`.

```python
from kreyolib.corpus import STOP_WORDS, CHAT_ABBRVS_MAP, SAMPLE_SENTENCES
```

### Stop Words ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolib.corpus.stop_words))

115 Haitian Creole stop words as a `frozenset`, derived from spaCy's Haitian Creole list under the MIT License. Useful as a default filter when you want function words out of the way.

```python
len(STOP_WORDS)
# 115

"te" in STOP_WORDS
# True
```

### Chat Abbreviations ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolib.corpus.chat_abbrvs))

80 informal and SMS-style abbreviations mapped to their expanded forms, as a `dict`. Compiled from personal WhatsApp logs, so coverage is uneven and skewed toward casual registers. `normalize_orthography` applies this map for you.

```python
CHAT_ABBRVS_MAP["avk"]
# 'avèk'

CHAT_ABBRVS_MAP["bjr"]
# 'bonjou'
```

### Sample Sentences ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolib.corpus.sample_sentences))

1,000 Haitian Creole sentences as a `set`, for tests, examples, and experimentation. Sampled from the MIT-Haiti educational corpus (via CreoleVal) with a fixed seed, so the sample is reproducible.

```python
len(SAMPLE_SENTENCES)
# 1000

sorted(SAMPLE_SENTENCES)[43]
# '1- Site kat (4) règ ijyèn ki gen rapò ak kò ki ka ede yon moun rete an sante.'
```

The sentences are a modified derivative of the MIT-Haiti corpus, licensed under CC 4.0. The source and license notice is embedded in the [module source](https://github.com/AyitiDev/kreyolib/blob/main/src/kreyolib/corpus/sample_sentences.py). Regenerate with `python scripts/build_sent_corpus.py`.

## Advanced Models & Intelligence

### POS Tagger ([API](https://github.com/AyitiDev/kreyolib/blob/main/API_REFERENCES.md#kreyolibtaggerpostag))

Built on Universal Dependencies treebanks (Autogramm, Adolphe) with custom preprocessing and French-based proper noun handling. See the [Tagger Source Code](https://github.com/AyitiDev/kreyolib/tree/main/src/kreyolib/tagger) for training details.

Tag a raw sentence:

```python
from kreyolib.tagger.pos import tag

tag("Map vini demen nan maten pou n al travay ansanm.")
# [('M', 'PRON'), ('ap', 'AUX'), ('vini', 'VERB'), ('demen', 'NOUN'), ('nan', 'ADP'),
#  ('maten', 'NOUN'), ('pou', 'SCONJ'), ('n', 'PRON'), ('al', 'VERB'), ('travay', 'NOUN'),
#  ('ansanm', 'ADV'), ('.', 'PUNCT')]
```

Or a pre-tokenized list:

```python
tag(["Mwen", "rele", "Jan", ",", "e", "mwen", "abite", "Okay", "."])
# [('Mwen', 'PRON'), ('rele', 'VERB'), ('Jan', 'PROPN'), (',', 'PUNCT'), ('e', 'CCONJ'),
#  ('mwen', 'PRON'), ('abite', 'VERB'), ('Okay', 'NOUN'), ('.', 'PUNCT')]
```

---

## Roadmap & Progress / Plan Travay

- [x] **1. Normalization & Preprocessing**
  - [x] Text standardization and modernization
  - [x] Contraction expansion
  - [x] Diacritics remover
- [x] **2. Conversion**
  - [x] Number-to-text conversion in Kreyòl with bidirectional support
  - [x] Datetime-to-text conversion in Kreyòl with bidirectional support
- [x] **3. Corpus & Datasets**
  - [x] Stop words
  - [x] Chat/informal abbreviations
  - [x] Sentences
- [x] **4. Tokenization & Segmentation**
  - [x] Context-aware Word tokenizer
  - [x] Sentence boundary splitter (with support for mention, and hashtag)
  - [x] Subword tokenization via Byte-Pair Encoding and rules
- [x] **5. Phonetics & Syntax**
  - [x] Text-to-phonetics and IPA generation
  - [x] CV syllabification engine
- [ ] **5. Advanced Models & Intelligence**
  - [x] Part-of-Speech (POS) tagging engine (ml)
  - [ ] Named Entity Recognition for Haitian entities (ml)
  - [ ] Lexicon-based sentiment analysis engine
  - [ ] Sentence/Next-word predictor
  - [ ] Spell-checking engine


### How People Can Contribute

For ways to contribute, see [Contributing Guide](https://github.com/AyitiDev/kreyolib/blob/main/CONTRIBUTING.md).

> This is a community-driven project to give Haitian Creole a stronger place in the AI and NLP ecosystem.
