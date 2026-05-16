# -*- coding: utf-8 -*-
"""
Unicode Normalization Utilities
Implements NFC normalization as required by Unicode Standard Annex #15
"""

import unicodedata


def normalize_nfc(text: str) -> str:
    """
    Normalize Unicode string to NFC (Normalization Form Canonical Composition).
    
    NFC is required for consistent Devanagari and other script comparisons.
    It ensures that characters are represented in their composed form.
    
    Reference: Unicode Standard Annex #15
    https://unicode.org/reports/tr15/
    
    Args:
        text: Input string in any Unicode script
        
    Returns:
        NFC normalized string
        
    Example:
        >>> normalize_nfc("राम")  # May contain decomposed characters
        'राम'  # Returns composed form
    """
    if not text:
        return text
    return unicodedata.normalize('NFC', text)


def is_empty_or_whitespace(text: str) -> bool:
    """
    Check if text is empty or contains only whitespace characters.
    
    Args:
        text: Input string to check
        
    Returns:
        True if empty or whitespace only, False otherwise
        
    Example:
        >>> is_empty_or_whitespace("")
        True
        >>> is_empty_or_whitespace("   ")
        True
        >>> is_empty_or_whitespace("राम")
        False
    """
    if not text:
        return True
    return text.strip() == ""


def split_email(email: str) -> tuple[str, str] | None:
    """
    Split email address into local part and domain.
    
    Args:
        email: Email address string
        
    Returns:
        Tuple of (local_part, domain) if valid format
        None if email doesn't contain exactly one @ symbol
        
    Example:
        >>> split_email("राम@नेपाल.नेपाल")
        ('राम', 'नेपाल.नेपाल')
        >>> split_email("invalid@@email")
        None
        >>> split_email("no-at-sign")
        None
    """
    if not email or '@' not in email:
        return None
    
    parts = email.split('@')
    
    # Must have exactly one @ symbol
    if len(parts) != 2:
        return None
    
    local_part, domain = parts
    return (local_part, domain)
