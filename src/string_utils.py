"""String manipulation utilities."""

import re
from collections import Counter


def reverse_string(s):
    """Return the reversed string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return s[::-1]


def is_palindrome(s):
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    return cleaned == cleaned[::-1]


def count_vowels(s):
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return sum(1 for c in s.lower() if c in 'aeiou')


def count_consonants(s):
    """Count the number of consonants in a string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return sum(1 for c in s.lower() if c.isalpha() and c not in 'aeiou')


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    return ' '.join(word.capitalize() for word in s.split())


def snake_to_camel(s):
    """Convert snake_case string to camelCase."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    parts = s.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])


def camel_to_snake(s):
    """Convert camelCase string to snake_case."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    result = re.sub(r'([A-Z])', r'_\1', s)
    return result.lower().lstrip('_')


def truncate(s, max_length, suffix='...'):
    """Truncate string to max_length, adding suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as suffix")
    if len(s) <= max_length:
        return s
    return s[:max_length - len(suffix)] + suffix


def word_frequency(s):
    """Return a dictionary of word frequencies in the string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    words = re.findall(r'\b\w+\b', s.lower())
    return dict(Counter(words))


def remove_duplicates(s):
    """Remove duplicate characters from a string, preserving order."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    seen = set()
    result = []
    for c in s:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return ''.join(result)


def is_anagram(s1, s2):
    """Check if two strings are anagrams of each other."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Expected strings")
    cleaned1 = re.sub(r'[^a-zA-Z]', '', s1).lower()
    cleaned2 = re.sub(r'[^a-zA-Z]', '', s2).lower()
    return sorted(cleaned1) == sorted(cleaned2)


def caesar_cipher(s, shift):
    """Apply Caesar cipher with given shift to a string."""
    if not isinstance(s, str):
        raise TypeError("Expected a string")
    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer")
    result = []
    for c in s:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result.append(chr((ord(c) - base + shift) % 26 + base))
        else:
            result.append(c)
    return ''.join(result)
