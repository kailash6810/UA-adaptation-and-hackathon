# -*- coding: utf-8 -*-
"""
Core Email and Domain Validation
Implements RFC 6531 (SMTPUTF8), RFC 6532 (EAI), RFC 5891 (IDNA2008), and UTS#46
"""

import re
import idna
from email_validator import validate_email as ev_validate_email, EmailNotValidError

from normalizer import normalize_nfc, split_email, is_empty_or_whitespace
from script_detector import detect_script, has_mixed_scripts_in_label
from error_messages import get_error


def validate_email_address(email: str) -> dict:
    """
    Validate an internationalized email address conforming to
    RFC 6531 (SMTPUTF8) and RFC 6532 (EAI).
    
    Standards:
    - RFC 6531: SMTP Extension for Internationalized Email
    - RFC 6532: Internationalized Email Headers
    - Allows Unicode characters in local part and domain
    - Requires NFC normalization
    
    Args:
        email: Email address to validate (may contain Unicode)
        
    Returns:
        Dictionary with validation results:
        {
            "valid": bool,
            "input": str,
            "normalized": str,
            "local_part": str,
            "domain": str,
            "punycode_domain": str,
            "script": dict,
            "standard": str,
            "error": dict or None
        }
        
    Example:
        >>> validate_email_address("राम@नेपाल.नेपाल")
        {
            "valid": True,
            "input": "राम@नेपाल.नेपाल",
            "normalized": "राम@नेपाल.नेपाल",
            "local_part": "राम",
            "domain": "नेपाल.नेपाल",
            "punycode_domain": "xn--l2ber8dy.xn--l2ber8dy",
            "script": {"name": "Devanagari", "emoji": "🇳🇵", "is_multilingual": False},
            "standard": "RFC6531 SMTPUTF8 + RFC6532 EAI",
            "error": None
        }
    """
    result = {
        "valid": False,
        "input": email,
        "normalized": None,
        "local_part": None,
        "domain": None,
        "punycode_domain": None,
        "script": None,
        "standard": "RFC6531 SMTPUTF8 + RFC6532 EAI",
        "error": None
    }
    
    # Step 1: Normalize to NFC
    if not email:
        result["error"] = get_error("missing_at")
        return result
    
    normalized = normalize_nfc(email)
    result["normalized"] = normalized
    
    # Step 2: Check for exactly one @ symbol
    parts = split_email(normalized)
    if parts is None:
        result["error"] = get_error("missing_at")
        return result
    
    local_part, domain = parts
    result["local_part"] = local_part
    result["domain"] = domain
    
    # Step 3: Validate local part is not empty
    if is_empty_or_whitespace(local_part):
        result["error"] = get_error("empty_local")
        return result
    
    # Step 4: Validate domain is not empty
    if is_empty_or_whitespace(domain):
        result["error"] = get_error("empty_domain")
        return result
    
    # Step 5: Validate local part characters
    # Allow Unicode letters, digits, combining marks, and special chars: . _ + -
    # Check each character individually for better Unicode support
    import unicodedata
    
    valid_local = True
    for char in local_part:
        # Get Unicode category
        category = unicodedata.category(char)
        # Allow:
        # - Letters (L*)
        # - Numbers (N*)
        # - Marks (M*) - combining characters like vowel signs
        # - Special characters: . _ + -
        if not (category.startswith('L') or 
                category.startswith('N') or 
                category.startswith('M') or 
                char in '._+-'):
            valid_local = False
            break
    
    if not valid_local:
        result["error"] = get_error("invalid_local_part")
        return result
    
    # Step 6: Validate domain using domain validator
    domain_result = validate_domain_name(domain)
    if not domain_result["valid"]:
        result["error"] = domain_result["error"]
        return result
    
    result["punycode_domain"] = domain_result["punycode_form"]
    
    # Step 7: Use email-validator library for additional validation
    try:
        # Construct email with punycode domain for email-validator
        ascii_email = f"{local_part}@{domain_result['punycode_form']}"
        
        # Validate with SMTPUTF8 support
        validation = ev_validate_email(
            normalized,
            check_deliverability=False,
            allow_smtputf8=True
        )
        
    except EmailNotValidError as e:
        # Map email-validator errors to our bilingual format
        error_msg = str(e)
        if "domain" in error_msg.lower():
            result["error"] = get_error("invalid_domain")
        elif "local" in error_msg.lower() or "@" in error_msg:
            result["error"] = get_error("invalid_local_part")
        else:
            result["error"] = get_error("general_error")
        return result
    except Exception as e:
        result["error"] = get_error("general_error")
        return result
    
    # Step 8: Detect script
    result["script"] = detect_script(normalized)
    
    # Success!
    result["valid"] = True
    result["error"] = None
    
    return result


def validate_domain_name(domain: str) -> dict:
    """
    Validate domain name conforming to IDNA2008 (RFC 5891) and UTS#46.
    
    Standards:
    - RFC 5891: Internationalized Domain Names in Applications (IDNA2008)
    - UTS#46: Unicode IDNA Compatibility Processing
    - Allows Unicode characters in domain labels
    - Converts to Punycode for DNS compatibility
    
    Args:
        domain: Domain name to validate (may contain Unicode)
        
    Returns:
        Dictionary with validation results:
        {
            "valid": bool,
            "input": str,
            "normalized": str,
            "unicode_form": str,
            "punycode_form": str,
            "labels": list,
            "script": dict,
            "standard": str,
            "error": dict or None
        }
        
    Example:
        >>> validate_domain_name("नेपाल.नेपाल")
        {
            "valid": True,
            "input": "नेपाल.नेपाल",
            "normalized": "नेपाल.नेपाल",
            "unicode_form": "नेपाल.नेपाल",
            "punycode_form": "xn--l2ber8dy.xn--l2ber8dy",
            "labels": ["नेपाल", "नेपाल"],
            "script": {"name": "Devanagari", "emoji": "🇳🇵", "is_multilingual": False},
            "standard": "IDNA2008 (RFC5891) + UTS#46",
            "error": None
        }
    """
    result = {
        "valid": False,
        "input": domain,
        "normalized": None,
        "unicode_form": None,
        "punycode_form": None,
        "labels": None,
        "script": None,
        "standard": "IDNA2008 (RFC5891) + UTS#46",
        "error": None
    }
    
    # Step 1: Normalize to NFC
    if not domain:
        result["error"] = get_error("empty_domain")
        return result
    
    normalized = normalize_nfc(domain)
    result["normalized"] = normalized
    result["unicode_form"] = normalized
    
    # Step 2: Check domain is not empty or whitespace
    if is_empty_or_whitespace(normalized):
        result["error"] = get_error("empty_domain")
        return result
    
    # Step 3: Check total domain length (≤ 253 characters)
    if len(normalized) > 253:
        result["error"] = get_error("domain_too_long")
        return result
    
    # Step 4: Split domain into labels
    labels = normalized.split('.')
    result["labels"] = labels
    
    # Step 5: Check domain has at least 2 labels (has a TLD)
    if len(labels) < 2:
        result["error"] = get_error("no_tld")
        return result
    
    # Step 6: Validate each label
    punycode_labels = []
    
    for label in labels:
        # Check label is not empty
        if not label or is_empty_or_whitespace(label):
            result["error"] = get_error("invalid_domain")
            return result
        
        # Check label does not start or end with hyphen
        if label.startswith('-') or label.endswith('-'):
            result["error"] = get_error("invalid_label_start")
            return result
        
        # Check for mixed scripts (homograph attack prevention)
        if has_mixed_scripts_in_label(label):
            result["error"] = get_error("mixed_scripts")
            return result
        
        # Encode label using IDNA2008
        try:
            # Use idna library with IDNA2008 algorithm
            encoded_label = idna.encode(label, uts46=True).decode('ascii')
            punycode_labels.append(encoded_label)
            
            # Check encoded label length (≤ 63 characters)
            if len(encoded_label) > 63:
                result["error"] = get_error("label_too_long")
                return result
                
        except idna.IDNAError as e:
            result["error"] = get_error("invalid_domain")
            return result
        except Exception as e:
            result["error"] = get_error("invalid_domain")
            return result
    
    # Step 7: Construct punycode domain
    result["punycode_form"] = '.'.join(punycode_labels)
    
    # Step 8: Detect script
    result["script"] = detect_script(normalized)
    
    # Success!
    result["valid"] = True
    result["error"] = None
    
    return result


def validate_batch(inputs: list[str]) -> dict:
    """
    Validate a list of emails or domains.
    
    Auto-detects whether each input is an email (contains @) or domain.
    
    Args:
        inputs: List of email addresses or domain names
        
    Returns:
        Dictionary with batch results:
        {
            "total": int,
            "valid_count": int,
            "invalid_count": int,
            "results": [
                {
                    "input": str,
                    "type": "email" or "domain",
                    "valid": bool,
                    "details": dict (full validation result)
                },
                ...
            ]
        }
        
    Example:
        >>> validate_batch(["राम@नेपाल.नेपाल", "invalid@@", "example.com"])
        {
            "total": 3,
            "valid_count": 2,
            "invalid_count": 1,
            "results": [...]
        }
    """
    results = []
    valid_count = 0
    invalid_count = 0
    
    for input_str in inputs:
        # Auto-detect type
        input_type = "email" if '@' in input_str else "domain"
        
        # Validate based on type
        if input_type == "email":
            validation_result = validate_email_address(input_str)
        else:
            validation_result = validate_domain_name(input_str)
        
        # Count valid/invalid
        if validation_result["valid"]:
            valid_count += 1
        else:
            invalid_count += 1
        
        # Add to results
        results.append({
            "input": input_str,
            "type": input_type,
            "valid": validation_result["valid"],
            "details": validation_result
        })
    
    return {
        "total": len(inputs),
        "valid_count": valid_count,
        "invalid_count": invalid_count,
        "results": results
    }


def get_validation_info() -> dict:
    """
    Get information about supported standards and scripts.
    
    Returns:
        Dictionary with validator capabilities
    """
    return {
        "standards": [
            "RFC 6531 - SMTP Extension for Internationalized Email (SMTPUTF8)",
            "RFC 6532 - Internationalized Email Headers (EAI)",
            "RFC 5891 - Internationalized Domain Names in Applications (IDNA2008)",
            "UTS#46 - Unicode IDNA Compatibility Processing",
            "UAX#15 - Unicode Normalization Forms (NFC)"
        ],
        "scripts_supported": [
            "Devanagari (🇳🇵)",
            "Arabic (🇸🇦)",
            "Chinese/CJK (🇨🇳)",
            "Cyrillic (🇷🇺)",
            "Tamil (🇮🇳)",
            "Latin/ASCII (🌐)"
        ],
        "features": [
            "Unicode NFC normalization",
            "Mixed script detection (homograph attack prevention)",
            "Punycode conversion",
            "Bilingual error messages (English + Nepali)",
            "Batch validation"
        ]
    }
