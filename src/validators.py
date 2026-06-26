"""Input validation utilities."""

import re
from datetime import datetime


def is_valid_email(email):
    """Validate an email address format."""
    if not isinstance(email, str):
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Validate a URL format."""
    if not isinstance(url, str):
        return False
    pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$'
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip):
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        return False
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == '0':
            return False
    return True


def is_valid_phone(phone):
    """Validate a US phone number format."""
    if not isinstance(phone, str):
        return False
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    if cleaned.startswith('+1'):
        cleaned = cleaned[2:]
    elif cleaned.startswith('1') and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r'^\d{10}$', cleaned))


def is_valid_date(date_string, fmt='%Y-%m-%d'):
    """Validate a date string against a given format."""
    if not isinstance(date_string, str):
        return False
    try:
        datetime.strptime(date_string, fmt)
        return True
    except ValueError:
        return False


def is_valid_credit_card(number):
    """Validate a credit card number using the Luhn algorithm."""
    if not isinstance(number, str):
        return False
    cleaned = number.replace(' ', '').replace('-', '')
    if not cleaned.isdigit() or len(cleaned) < 13 or len(cleaned) > 19:
        return False
    digits = [int(d) for d in cleaned]
    digits.reverse()
    total = 0
    for i, d in enumerate(digits):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def is_strong_password(password):
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if not isinstance(password, str):
        return False
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True


def is_valid_hex_color(color):
    """Validate a hex color code."""
    if not isinstance(color, str):
        return False
    return bool(re.match(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$', color))


def is_valid_json_string(s):
    """Check if a string is valid JSON."""
    import json
    if not isinstance(s, str):
        return False
    try:
        json.loads(s)
        return True
    except (json.JSONDecodeError, ValueError):
        return False


def validate_range(value, min_val=None, max_val=None):
    """Validate that a numeric value is within a given range."""
    if not isinstance(value, (int, float)):
        raise TypeError("Value must be a number")
    if min_val is not None and value < min_val:
        return False
    if max_val is not None and value > max_val:
        return False
    return True
