# -*- coding: utf-8 -*-
"""
Bilingual Error Messages
Provides error messages in English and Nepali for validation failures
"""

ERRORS = {
    "missing_at": {
        "en": "Email must contain exactly one @ symbol",
        "ne": "इमेलमा एउटा मात्र @ हुनु पर्छ"
    },
    "empty_local": {
        "en": "Local part (before @) cannot be empty",
        "ne": "@ अघिको भाग खाली हुन सक्दैन"
    },
    "empty_domain": {
        "en": "Domain (after @) cannot be empty",
        "ne": "@ पछिको डोमेन खाली हुन सक्दैन"
    },
    "invalid_domain": {
        "en": "Domain name is not valid",
        "ne": "डोमेन नाम मान्य छैन"
    },
    "mixed_scripts": {
        "en": "Mixed scripts in one label are not allowed (homograph attack risk)",
        "ne": "एउटै लेबलमा मिश्रित लिपि मान्य छैन"
    },
    "label_too_long": {
        "en": "Domain label exceeds maximum 63 characters",
        "ne": "डोमेन लेबल ६३ अक्षरभन्दा बढी हुन सक्दैन"
    },
    "domain_too_long": {
        "en": "Domain name exceeds maximum 253 characters",
        "ne": "डोमेन नाम २५३ अक्षरभन्दा बढी हुन सक्दैन"
    },
    "invalid_label_start": {
        "en": "Domain label cannot start or end with a hyphen",
        "ne": "डोमेन लेबल हाइफनले सुरु वा अन्त हुन सक्दैन"
    },
    "invalid_characters": {
        "en": "Email contains invalid characters",
        "ne": "इमेलमा अमान्य अक्षरहरू छन्"
    },
    "no_tld": {
        "en": "Domain must have a valid top-level domain",
        "ne": "डोमेनमा मान्य TLD हुनु पर्छ"
    },
    "invalid_local_part": {
        "en": "Local part contains invalid characters",
        "ne": "स्थानीय भागमा अमान्य अक्षरहरू छन्"
    },
    "general_error": {
        "en": "Validation failed",
        "ne": "प्रमाणीकरण असफल भयो"
    }
}


def get_error(key: str, lang: str = "both") -> str | dict:
    """
    Get error message in specified language(s).
    
    Args:
        key: Error key from ERRORS dictionary
        lang: Language selection - "en", "ne", or "both"
        
    Returns:
        If lang="en": English message string
        If lang="ne": Nepali message string
        If lang="both": Dictionary with both languages
        
    Example:
        >>> get_error("missing_at", "en")
        'Email must contain exactly one @ symbol'
        >>> get_error("missing_at", "ne")
        'इमेलमा एउटा मात्र @ हुनु पर्छ'
        >>> get_error("missing_at", "both")
        {'en': 'Email must contain exactly one @ symbol', 'ne': 'इमेलमा एउटा मात्र @ हुनु पर्छ'}
    """
    if key not in ERRORS:
        key = "general_error"
    
    error_dict = ERRORS[key]
    
    if lang == "en":
        return error_dict["en"]
    elif lang == "ne":
        return error_dict["ne"]
    else:  # lang == "both"
        return error_dict


def format_error_message(key: str) -> str:
    """
    Format error message with both English and Nepali.
    
    Args:
        key: Error key from ERRORS dictionary
        
    Returns:
        Formatted string: "English message / Nepali message"
        
    Example:
        >>> format_error_message("missing_at")
        'Email must contain exactly one @ symbol / इमेलमा एउटा मात्र @ हुनु पर्छ'
    """
    error = get_error(key, "both")
    return f"{error['en']} / {error['ne']}"


def get_all_errors() -> dict:
    """
    Get all available error messages.
    
    Returns:
        Complete ERRORS dictionary
    """
    return ERRORS
