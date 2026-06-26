"""Tests for string_utils module."""

import pytest

from src.string_utils import (
    reverse_string,
    is_palindrome,
    count_vowels,
    count_consonants,
    capitalize_words,
    snake_to_camel,
    camel_to_snake,
    truncate,
    word_frequency,
    remove_duplicates,
    is_anagram,
    caesar_cipher,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_palindrome(self):
        assert reverse_string("aba") == "aba"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5

    def test_empty(self):
        assert count_vowels("") == 0

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("abc123") == 2

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            count_consonants(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_underscores(self):
        assert snake_to_camel("a_b_c_d") == "aBCD"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_starts_with_uppercase(self):
        assert camel_to_snake("HelloWorld") == "hello_world"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_max_length_too_short_raises(self):
        with pytest.raises(ValueError, match="max_length"):
            truncate("hello", 2, suffix="...")

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat and the dog")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_empty(self):
        assert word_frequency("") == {}

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            word_frequency(123)


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("aabbcc") == "abc"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_preserves_order(self):
        assert remove_duplicates("banana") == "ban"

    def test_empty(self):
        assert remove_duplicates("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            remove_duplicates(123)


class TestIsAnagram:
    def test_anagrams(self):
        assert is_anagram("listen", "silent") is True

    def test_not_anagrams(self):
        assert is_anagram("hello", "world") is False

    def test_case_insensitive(self):
        assert is_anagram("Listen", "Silent") is True

    def test_with_spaces(self):
        assert is_anagram("dormitory", "dirty room") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_anagram(123, "abc")


class TestCaesarCipher:
    def test_shift_right(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_non_alpha_preserved(self):
        assert caesar_cipher("a1b2", 1) == "b1c2"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"

    def test_zero_shift(self):
        assert caesar_cipher("hello", 0) == "hello"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            caesar_cipher(123, 1)

    def test_non_integer_shift_raises(self):
        with pytest.raises(TypeError):
            caesar_cipher("abc", 1.5)
