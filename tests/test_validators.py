"""Tests for validators module."""

import pytest

from src.validators import (
    is_valid_email,
    is_valid_url,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_date,
    is_valid_credit_card,
    is_strong_password,
    is_valid_hex_color,
    is_valid_json_string,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name+tag@domain.co") is True
        assert is_valid_email("test123@sub.domain.org") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("user") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("@domain.com") is False
        assert is_valid_email("user@domain") is False

    def test_non_string_input(self):
        assert is_valid_email(123) is False
        assert is_valid_email(None) is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://example.com") is True
        assert is_valid_url("https://example.com/path") is True
        assert is_valid_url("https://sub.domain.co") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("http://") is False

    def test_non_string_input(self):
        assert is_valid_url(123) is False


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1") is True
        assert is_valid_ipv4("0.0.0.0") is True
        assert is_valid_ipv4("255.255.255.255") is True
        assert is_valid_ipv4("10.0.0.1") is True

    def test_invalid_ips(self):
        assert is_valid_ipv4("256.0.0.0") is False
        assert is_valid_ipv4("1.2.3") is False
        assert is_valid_ipv4("1.2.3.4.5") is False
        assert is_valid_ipv4("01.02.03.04") is False
        assert is_valid_ipv4("abc.def.ghi.jkl") is False
        assert is_valid_ipv4("") is False

    def test_non_string_input(self):
        assert is_valid_ipv4(12345) is False


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("1234567890") is True
        assert is_valid_phone("(123) 456-7890") is True
        assert is_valid_phone("123-456-7890") is True
        assert is_valid_phone("+1 123 456 7890") is True
        assert is_valid_phone("11234567890") is True

    def test_invalid_phones(self):
        assert is_valid_phone("123") is False
        assert is_valid_phone("") is False
        assert is_valid_phone("abcdefghij") is False

    def test_non_string_input(self):
        assert is_valid_phone(1234567890) is False


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2000-12-31") is True

    def test_invalid_dates(self):
        assert is_valid_date("2024-13-01") is False
        assert is_valid_date("not-a-date") is False
        assert is_valid_date("") is False

    def test_custom_format(self):
        assert is_valid_date("15/01/2024", fmt="%d/%m/%Y") is True
        assert is_valid_date("2024-01-15", fmt="%d/%m/%Y") is False

    def test_non_string_input(self):
        assert is_valid_date(20240115) is False


class TestIsValidCreditCard:
    def test_valid_cards(self):
        assert is_valid_credit_card("4532015112830366") is True
        assert is_valid_credit_card("4532 0151 1283 0366") is True

    def test_invalid_cards(self):
        assert is_valid_credit_card("1234567890123456") is False
        assert is_valid_credit_card("123") is False
        assert is_valid_credit_card("abcdefghijklmnop") is False
        assert is_valid_credit_card("") is False

    def test_non_string_input(self):
        assert is_valid_credit_card(4532015112830366) is False


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("MyP@ss1word") is True
        assert is_strong_password("Str0ng!Pass") is True

    def test_weak_passwords(self):
        assert is_strong_password("short1!") is False
        assert is_strong_password("alllowercase1!") is False
        assert is_strong_password("ALLUPPERCASE1!") is False
        assert is_strong_password("NoDigits!!") is False
        assert is_strong_password("NoSpecial1a") is False

    def test_non_string_input(self):
        assert is_strong_password(12345678) is False


class TestIsValidHexColor:
    def test_valid_colors(self):
        assert is_valid_hex_color("#fff") is True
        assert is_valid_hex_color("#FFF") is True
        assert is_valid_hex_color("#ff00ff") is True
        assert is_valid_hex_color("#123ABC") is True

    def test_invalid_colors(self):
        assert is_valid_hex_color("fff") is False
        assert is_valid_hex_color("#ff") is False
        assert is_valid_hex_color("#gggggg") is False
        assert is_valid_hex_color("") is False

    def test_non_string_input(self):
        assert is_valid_hex_color(123) is False


class TestIsValidJsonString:
    def test_valid_json(self):
        assert is_valid_json_string('{"key": "value"}') is True
        assert is_valid_json_string('[1, 2, 3]') is True
        assert is_valid_json_string('"hello"') is True
        assert is_valid_json_string('null') is True

    def test_invalid_json(self):
        assert is_valid_json_string('{invalid}') is False
        assert is_valid_json_string('') is False

    def test_non_string_input(self):
        assert is_valid_json_string(123) is False


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, min_val=0, max_val=10) is True
        assert validate_range(0, min_val=0) is True
        assert validate_range(10, max_val=10) is True

    def test_outside_range(self):
        assert validate_range(-1, min_val=0) is False
        assert validate_range(11, max_val=10) is False

    def test_no_bounds(self):
        assert validate_range(999) is True

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="number"):
            validate_range("abc")
