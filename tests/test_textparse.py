# tests/test_textparse.py
from pipeline.textparse import parse_amount, parse_date, parse_time

def test_parse_amount_indonesian_thousands():
    assert parse_amount("Rp30.000") == 30000.0

def test_parse_amount_english_thousands():
    assert parse_amount("PRICE : 30,000 DC") == 30000.0

def test_parse_amount_decimal_comma():
    assert parse_amount("Rp30.500,75") == 30500.75

def test_parse_amount_bare_int_is_none():
    assert parse_amount("2986") is None

def test_parse_date_slash():
    assert parse_date("DATE : 04/12/2026") == "2026-12-04"

def test_parse_date_long_form():
    assert parse_date("Friday, 30 October 2026") == "2026-10-30"

def test_parse_time_colon():
    assert parse_time("TIME: 18:41:10") == "18:41"

def test_parse_time_dot():
    assert parse_time("12.46") == "12:46"
