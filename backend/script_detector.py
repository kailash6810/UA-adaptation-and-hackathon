# -*- coding: utf-8 -*-
"""
Unicode Script Detection
Detects writing scripts in internationalized text for security and validation
"""

import unicodedata
from collections import Counter


# Unicode block ranges for major scripts
SCRIPT_RANGES = {
    'Devanagari': (0x0900, 0x097F, '🇳🇵'),
    'Arabic': (0x0600, 0x06FF, '🇸🇦'),
    'Chinese': (0x4E00, 0x9FFF, '🇨🇳'),
    'Cyrillic': (0x0400, 0x04FF, '🇷🇺'),
    'Tamil': (0x0B80, 0x0BFF, '🇮🇳'),
}


def get_char_script(char: str) -> str:
    """
    Determine the script of a single character.
    
    Args:
        char: Single character to analyze
        
    Returns:
        Script name or 'Latin' for ASCII/default
    """
    if not char or char.isspace():
        return 'Common'
    
    code_point = ord(char)
    
    # Check against known script ranges
    for script_name, (start, end, _) in SCRIPT_RANGES.items():
        if start <= code_point <= end:
            return script_name
    
    # Check if it's ASCII/Latin
    if 0x0041 <= code_point <= 0x007A or 0x0061 <= code_point <= 0x007A:
        return 'Latin'
    
    # Try to get script from Unicode name
    try:
        char_name = unicodedata.name(char, '')
        if 'DEVANAGARI' in char_name:
            return 'Devanagari'
        elif 'ARABIC' in char_name:
            return 'Arabic'
        elif 'CJK' in char_name or 'IDEOGRAPH' in char_name:
            return 'Chinese'
        elif 'CYRILLIC' in char_name:
            return 'Cyrillic'
        elif 'TAMIL' in char_name:
            return 'Tamil'
        elif 'LATIN' in char_name:
            return 'Latin'
    except ValueError:
        pass
    
    # Default to Latin for unrecognized characters
    return 'Latin'


def detect_script(text: str) -> dict:
    """
    Detect the primary script used in text and check for mixed scripts.
    
    Analyzes all characters and determines:
    - Primary script (most common)
    - Whether multiple scripts are mixed
    - Appropriate emoji flag
    
    Args:
        text: Input text in any Unicode script
        
    Returns:
        Dictionary with:
        - name: Primary script name
        - emoji: Flag emoji representing the script
        - is_multilingual: True if multiple scripts detected
        
    Example:
        >>> detect_script("राम@नेपाल.नेपाल")
        {'name': 'Devanagari', 'emoji': '🇳🇵', 'is_multilingual': False}
        >>> detect_script("ram@नेपाल.com")
        {'name': 'Devanagari', 'emoji': '🇳🇵', 'is_multilingual': True}
    """
    if not text:
        return {
            'name': 'Latin',
            'emoji': '🌐',
            'is_multilingual': False
        }
    
    # Count scripts for each character (excluding common chars like @, ., -)
    scripts = []
    for char in text:
        if char.isalnum():  # Only count alphanumeric characters
            script = get_char_script(char)
            if script != 'Common':
                scripts.append(script)
    
    if not scripts:
        return {
            'name': 'Latin',
            'emoji': '🌐',
            'is_multilingual': False
        }
    
    # Count occurrences of each script
    script_counts = Counter(scripts)
    
    # Get the most common script
    primary_script = script_counts.most_common(1)[0][0]
    
    # Check if multilingual (more than one script present)
    unique_scripts = len(script_counts)
    is_multilingual = unique_scripts > 1
    
    # Get emoji for primary script
    emoji = '🌐'  # Default
    for script_name, (_, _, script_emoji) in SCRIPT_RANGES.items():
        if script_name == primary_script:
            emoji = script_emoji
            break
    
    return {
        'name': primary_script,
        'emoji': emoji,
        'is_multilingual': is_multilingual
    }


def has_mixed_scripts_in_label(label: str) -> bool:
    """
    Check if a single domain label contains mixed scripts.
    
    This is a security check for homograph attacks per UTS#46.
    A domain label should not mix scripts (e.g., Cyrillic 'а' with Latin 'a').
    
    Args:
        label: Single domain label (part between dots)
        
    Returns:
        True if label contains characters from multiple scripts
        False if label uses a single script consistently
        
    Example:
        >>> has_mixed_scripts_in_label("नेपाल")
        False
        >>> has_mixed_scripts_in_label("rаm")  # 'а' is Cyrillic
        True
        
    Reference:
        UTS#46: Unicode IDNA Compatibility Processing
        https://unicode.org/reports/tr46/
    """
    if not label:
        return False
    
    # Collect scripts for alphanumeric characters only
    scripts = set()
    for char in label:
        if char.isalnum():
            script = get_char_script(char)
            if script != 'Common':
                scripts.add(script)
    
    # Mixed if more than one script present
    return len(scripts) > 1


def get_script_examples() -> dict:
    """
    Get example email addresses for each supported script.
    
    Returns:
        Dictionary mapping script names to example emails
    """
    return {
        'Devanagari': 'राम@नेपाल.नेपाल',
        'Arabic': 'مثال@مثال.إختبار',
        'Chinese': '用户@例子.广告',
        'Cyrillic': 'пример@пример.испытание',
        'Tamil': 'பயனர்@உதாரணம்.இந்தியா',
        'Latin': 'user@example.com'
    }
