from datetime import datetime, timedelta, timezone

import pytest

from kreyolib.convert.datetime_to_text import datetime_to_text
from kreyolib.convert.num_to_text import num_to_text
from kreyolib.convert.text_to_datetime import text_to_datetime
from kreyolib.convert.text_to_num import text_to_num

REFERENCE = datetime(2026, 1, 1)


@pytest.mark.parametrize(
    "input_num, expected",
    [
        (0, "zewo"),
        (0.8, "zewo pwen uit"),
        (1.5, "en pwen senk"),
        (-12.75, "mwens douz pwen swasannkinz"),
        (1e-7, "zewo pwen zewo zewo zewo zewo zewo zewo en"),
        (0.17, "zewo pwen disèt"),
        (0.014, "zewo pwen zewo katòz"),
        (-5, "mwens senk"),
        (-11, "mwens onz"),
        (12, "douz"),
        (12.4, "douz pwen kat"),
        (20, "ven"),
        (-21, "mwens venteyen"),
        (-157, "mwens san senkannsèt"),
        (21, "venteyen"),
        (-32.1268, "mwens trannde pwen mil de san swasanntuit"),
        (-99, "mwens katrevendisnèf"),
        (223, "de san venntwa"),
        (1001, "mil en"),
        (1001.0, "mil en"),
        (1_000_000, "yon milyon"),
        (400_034, "kat san mil trannkat"),
    ],
)
def test_num_to_text_cardinal(input_num, expected):
    """Test that cardinal conversion produces correct Kreyòl words."""
    assert num_to_text(input_num) == expected


@pytest.mark.parametrize(
    "input_num, expected",
    [
        (1, "premye"),
        (2, "dezyèm"),
        (36, "trannsizyèm"),
        (90, "katrevendizyèm"),
        (12, "douzyèm"),
        (20, "ventyèm"),
        (21, "venteyinyèm"),
        (1001, "mil premye"),
    ],
)
def test_num_to_text_ordinal(input_num, expected):
    """Test that ordinal conversion produces correct Kreyòl words."""
    assert num_to_text(input_num, ordinal=True) == expected


@pytest.mark.parametrize(
    "number, ordinal, error_message",
    [
        (10**24, False, "too large"),
        (-1, True, "must be greater"),
        (3.14, True, "requires a integer"),
    ],
)
def test_num_to_text_guards(number, ordinal, error_message):
    """Test that the function has guards for invalid inputs."""
    with pytest.raises(ValueError, match=error_message):
        num_to_text(number, ordinal=ordinal)


@pytest.mark.parametrize(
    "input_text, fuzzy, expected",
    [
        ("mwens de san", False, -200),
        ("de mil san", False, 2100),
        ("yon milyon san uit", True, 1_000_108),
        ("san kat mil", False, 104000),
        ("mil de san", False, 1200),
        ("de san mil", False, 200000),
        ("zewo pwen disèt", False, 0.17),
        ("mil de sann kenz", True, 1215),
        ("en pwen krant kat", True, 1.44),
        ("Krateven disnèf", True, 99),
        ("katreven diznèf", True, 99),
        ("zewo pwen zewo uit", False, 0.08),
        ("mwen sis san mil katrevan", True, -600080),
        ("sen mil kant san senkant senk", True, 5455),
        ("kat milyon de san karantwa", True, 4_000_243),
        ("yon", False, 1),
        ("youn", False, 1),
        ("yon milyon san mil", False, 1_100_000),
        ("de milyon twa san karant senk mil sis san swasanndizuit", False, 2_345_678),
        ("senk san mil senk san", False, 500_500),
        ("yon milyon mil", False, 1_001_000),
    ],
)
def test_text_to_num(input_text, fuzzy, expected):
    """Test that word-formatted text converts back to the correct integer."""
    assert text_to_num(input_text, fuzzy=fuzzy) == expected


@pytest.mark.parametrize("number", [0.001, -1.002, 1e-7])
def test_decimal_round_trip_with_leading_zeros(number):
    assert text_to_num(num_to_text(number), fuzzy=False) == number


@pytest.mark.parametrize(
    "number, error_message",
    [
        ("Sa pa yon chif", "Unrecognized number word"),
        ("Kat mwens dis", "only appear at the start"),
        ("twa pwen twa pwen de", "can only contain one"),
        ("zewo zewo", "consecutive identical"),
        ("en pwen senk senk", "consecutive identical"),
        ("en pwen senk zewo zewo", "consecutive identical"),
        ("mil mil", "consecutive identical"),
        ("senk senk", "consecutive identical"),
        ("sann", "Unrecognized number word"),
        ("mil milyon", "strictly descending"),
        ("de mil twa mil", "strictly descending"),
        ("de san twa san", "only appear once in each group"),
    ],
)
def test_text_to_num_guards(number, error_message):
    """Test that the function has guards for invalid inputs."""
    with pytest.raises(ValueError, match=error_message):
        text_to_num(number, fuzzy=False)


@pytest.mark.parametrize(
    "input_dt, relative, ref, expected",
    [
        (datetime(2026, 9, 4), False, None, "vandredi 4 septanm 2026"),
        (datetime(2023, 12, 3, 15, 30, 42), False, None, "dimanch 3 desanm 2023, 15:30:42"),
        (-timedelta(weeks=4, days=8), True, REFERENCE, "sa gen 1 mwa e 5 jou"),
        (
            timedelta(weeks=12, days=7, hours=35),
            True,
            REFERENCE,
            "nan 3 mwa, 2 jou e 11 èdtan",
        ),
        (timedelta(days=1), True, REFERENCE, "nan 1 jou"),
        (timedelta(days=2), True, REFERENCE, "nan 2 jou"),
        (timedelta(days=7), True, REFERENCE, "nan 1 semèn"),
        (timedelta(days=8), True, REFERENCE, "nan 8 jou"),
        (timedelta(days=60), True, REFERENCE, "nan 2 mwa e 1 jou"),
        (-timedelta(days=10), True, REFERENCE, "sa gen 10 jou"),
        (REFERENCE, True, REFERENCE, "kounye a"),
        (timedelta(days=4), False, REFERENCE, "lendi 5 janvye 2026"),
        (timedelta(hours=5), True, REFERENCE, "jodi a, nan 5 èdtan"),
    ],
)
def test_datetime_to_text(input_dt, relative, ref, expected):
    """Test that datetime/timedelta conversion produces correct Kreyòl text."""
    assert datetime_to_text(input_dt, relative=relative, _ref=ref) == expected


@pytest.mark.parametrize(
    "input_text, fuzzy, expected",
    [
        ("2026-01-08 22:33", False, datetime(2026, 1, 8, 22, 33)),
        ("samdi 1 janvye 2019", False, datetime(2019, 1, 1)),
        ("2 fevr 2014", False, datetime(2014, 2, 2)),
        ("sa gen yon ane", False, datetime(2025, 1, 1)),
        ("sa gen 5 jou, kat semèn", False, datetime(2025, 11, 29)),
        ("sa gen sèt jou", False, datetime(2025, 12, 25)),
        ("semèn pase", False, datetime(2025, 12, 25)),
        ("madi pase", False, datetime(2025, 12, 30)),
        ("jedi pwochèn", False, datetime(2026, 1, 8)),
        ("demen", False, datetime(2026, 1, 2)),
        ("avan yè a 10:45", False, datetime(2025, 12, 30, 10, 45)),
        ("apre demen a 15è eka", False, datetime(2026, 1, 3, 15, 15)),
        ("jedi pase a 3è edmi", False, datetime(2025, 12, 25, 3, 30)),
        ("semèn pwochèn a 10h", False, datetime(2026, 1, 8, 10)),
        ("mwa kap vini a", False, datetime(2026, 2, 1)),
        ("semèn sa", False, datetime(2026, 1, 1)),
        ("mwa sa", False, datetime(2026, 1, 1)),
        ("ane sa a", False, datetime(2026, 1, 1)),
        ("demen a dizè", False, datetime(2026, 1, 2, 10)),
        ("samddi 1 janvye 2019", True, datetime(2019, 1, 1)),
        ("2 fevriy 2014", True, datetime(2014, 2, 2)),
        ("jedi pwochén", True, datetime(2026, 1, 8)),
        ("sa gen sètt jou", True, datetime(2025, 12, 25)),
        ("sa gen 5 jouu, kat semèn", True, datetime(2025, 11, 29)),
    ],
)
def test_text_to_datetime(input_text, fuzzy, expected):
    """Test that date-like text converts to the correct datetime."""
    assert text_to_datetime(input_text, fuzzy=fuzzy, _ref=REFERENCE) == expected


@pytest.mark.parametrize("input_text", ["kounye a", "kounyea", "kounya"])
@pytest.mark.parametrize("fuzzy", [False, True])
def test_text_to_datetime_now(input_text, fuzzy):
    """All spellings of now preserve the complete reference datetime."""
    reference = REFERENCE.replace(hour=14, minute=27, second=39, microsecond=123456)
    assert text_to_datetime(input_text, fuzzy=fuzzy, _ref=reference) == reference


def test_text_to_datetime_now_without_reference():
    """Now without an explicit reference resolves to the current time."""
    before = datetime.now()
    result = text_to_datetime("kounya")
    assert before <= result <= datetime.now()


def test_text_to_datetime_now_rejects_unparsed_suffix():
    """Now is a standalone expression, not a prefix for arbitrary text."""
    with pytest.raises(ValueError, match="error at pos"):
        text_to_datetime("kounya xyz", fuzzy=False, _ref=REFERENCE)


@pytest.mark.parametrize("fuzzy", [False, True])
@pytest.mark.parametrize(
    "expression, expected",
    [
        ("mwens sis minit", datetime(2025, 12, 31, 23, 57, tzinfo=timezone.utc)),
        ("mwens 6 minit", datetime(2025, 12, 31, 23, 57, tzinfo=timezone.utc)),
        ("sa gen sis minit", datetime(2025, 12, 31, 23, 57, tzinfo=timezone.utc)),
        ("nan sis minit", datetime(2026, 1, 1, 0, 9, tzinfo=timezone.utc)),
    ],
)
def test_text_to_datetime_duration_prefix(expression, expected, fuzzy):
    """Past and future duration prefixes preserve the timezone and direction."""
    reference = datetime(2026, 1, 1, 0, 3, tzinfo=timezone.utc)
    assert text_to_datetime(expression, fuzzy=fuzzy, _ref=reference) == expected


@pytest.mark.parametrize("expression", ["mwens", "mwens sis"])
def test_text_to_datetime_minus_requires_duration(expression):
    """A minus prefix is not a complete datetime without a count and unit."""
    with pytest.raises(ValueError, match="error at pos"):
        text_to_datetime(expression, fuzzy=False, _ref=REFERENCE)


def test_text_to_datetime_mwens_fuzzy_spelling():
    """A misspelled minus prefix is corrected only in fuzzy mode."""
    reference = datetime(2026, 1, 1, 0, 3, tzinfo=timezone.utc)
    assert text_to_datetime("mwenss sis minit", _ref=reference) == reference - timedelta(
        minutes=6
    )
    with pytest.raises(ValueError, match="error at pos"):
        text_to_datetime("mwenss sis minit", fuzzy=False, _ref=reference)
