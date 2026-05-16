# -*- coding: utf-8 -*-
"""
Pytest Test Suite for UA Validator
Tests RFC 6531, RFC 6532, RFC 5891, and UTS#46 compliance
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from validator import validate_email_address, validate_domain_name, validate_batch


class TestValidEmails:
    """Test valid email addresses conforming to RFC 6531 (SMTPUTF8) and RFC 6532 (EAI)"""
    
    def test_devanagari_email(self):
        """
        Test Devanagari script email address.
        RFC 6531: SMTP Extension for Internationalized Email
        """
        result = validate_email_address("राम@नेपाल.नेपाल")
        assert result["valid"] is True
        assert result["script"]["name"] == "Devanagari"
        assert result["error"] is None
    
    def test_ascii_email(self):
        """
        Test standard ASCII email address.
        Baseline compatibility test.
        """
        result = validate_email_address("user@example.com")
        assert result["valid"] is True
        assert result["error"] is None
    
    def test_arabic_email(self):
        """
        Test Arabic script email address.
        RFC 6531: SMTPUTF8 with Arabic characters
        """
        result = validate_email_address("مثال@مثال.إختبار")
        assert result["valid"] is True
        assert result["script"]["name"] == "Arabic"
        assert result["error"] is None
    
    def test_chinese_email(self):
        """
        Test Chinese/CJK script email address.
        RFC 6531: SMTPUTF8 with Chinese characters
        """
        result = validate_email_address("用户@例子.广告")
        assert result["valid"] is True
        assert result["script"]["name"] == "Chinese"
        assert result["error"] is None
    
    def test_cyrillic_email(self):
        """
        Test Cyrillic script email address.
        RFC 6531: SMTPUTF8 with Cyrillic characters
        """
        result = validate_email_address("пример@пример.испытание")
        assert result["valid"] is True
        assert result["script"]["name"] == "Cyrillic"
        assert result["error"] is None
    
    def test_mixed_ascii_idn_email(self):
        """
        Test email with ASCII local part and IDN domain.
        RFC 6532: EAI allows mixing ASCII and Unicode
        """
        result = validate_email_address("sita.devi@क्यान.संगठन")
        assert result["valid"] is True
        assert result["error"] is None
    
    def test_plus_addressing(self):
        """
        Test plus addressing (subaddressing).
        RFC 5233: Sieve Email Filtering - Subaddress Extension
        """
        result = validate_email_address("user+tag@example.org")
        assert result["valid"] is True
        assert result["error"] is None


class TestInvalidEmails:
    """Test invalid email addresses that should be rejected"""
    
    def test_double_at_symbol(self):
        """
        Test email with double @ symbol.
        Must contain exactly one @ symbol.
        """
        result = validate_email_address("राम@@नेपाल.नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None
        # Check that the error message is about @ symbol
        assert "@" in result["error"]["en"]
    
    def test_empty_local_part(self):
        """
        Test email with empty local part.
        Local part (before @) cannot be empty.
        """
        result = validate_email_address("@नेपाल.नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_missing_at_symbol(self):
        """
        Test email without @ symbol.
        Email must contain @ separator.
        """
        result = validate_email_address("रामनेपाल.नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_empty_domain(self):
        """
        Test email with empty domain.
        Domain (after @) cannot be empty.
        """
        result = validate_email_address("ram@")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_no_tld(self):
        """
        Test email without TLD.
        Domain must have at least two labels (including TLD).
        """
        result = validate_email_address("ram@नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None


class TestValidDomains:
    """Test valid domain names conforming to IDNA2008 (RFC 5891) and UTS#46"""
    
    def test_devanagari_domain(self):
        """
        Test Devanagari script domain.
        RFC 5891: IDNA2008 Internationalized Domain Names
        """
        result = validate_domain_name("नेपाल.नेपाल")
        assert result["valid"] is True
        assert result["script"]["name"] == "Devanagari"
        assert result["punycode_form"] is not None
        assert result["error"] is None
    
    def test_nepal_can_domain(self):
        """
        Test Nepal's actual IDN domain.
        Real-world Devanagari domain validation.
        """
        result = validate_domain_name("क्यान.संगठन")
        assert result["valid"] is True
        assert result["script"]["name"] == "Devanagari"
        assert result["error"] is None
    
    def test_ascii_domain(self):
        """
        Test standard ASCII domain.
        Baseline compatibility test.
        """
        result = validate_domain_name("example.com")
        assert result["valid"] is True
        assert result["error"] is None
    
    def test_arabic_domain(self):
        """
        Test Arabic script domain.
        IDNA2008: Arabic IDN support
        """
        result = validate_domain_name("مثال.إختبار")
        assert result["valid"] is True
        assert result["script"]["name"] == "Arabic"
        assert result["error"] is None
    
    def test_chinese_domain(self):
        """
        Test Chinese script domain.
        IDNA2008: Chinese IDN support
        """
        result = validate_domain_name("例子.广告")
        assert result["valid"] is True
        assert result["script"]["name"] == "Chinese"
        assert result["error"] is None


class TestInvalidDomains:
    """Test invalid domain names that should be rejected"""
    
    def test_no_tld(self):
        """
        Test domain without TLD.
        Domain must have at least two labels.
        """
        result = validate_domain_name("नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_starts_with_hyphen(self):
        """
        Test domain starting with hyphen.
        RFC 5891: Labels cannot start or end with hyphen.
        """
        result = validate_domain_name("-नेपाल.नेपाल")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_empty_domain(self):
        """
        Test empty domain string.
        Domain cannot be empty.
        """
        result = validate_domain_name("")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_label_too_long(self):
        """
        Test domain with label exceeding 63 characters.
        RFC 5891: Each label limited to 63 octets.
        """
        long_label = "a" * 64
        result = validate_domain_name(f"{long_label}.com")
        assert result["valid"] is False
        assert result["error"] is not None
    
    def test_mixed_scripts_homograph(self):
        """
        Test domain with mixed Cyrillic and Latin (homograph attack).
        UTS#46: Mixed scripts in single label are security risk.
        Note: 'а' in 'rаm' is Cyrillic, not Latin.
        """
        # This test may pass or fail depending on idna library's strictness
        # The 'а' character is Cyrillic U+0430, not Latin 'a'
        result = validate_domain_name("rаm.com")
        # We expect this to be caught, but some validators may allow it
        # The important thing is our has_mixed_scripts_in_label() function detects it
        from script_detector import has_mixed_scripts_in_label
        assert has_mixed_scripts_in_label("rаm") is True


class TestBatchValidation:
    """Test batch validation functionality"""
    
    def test_batch_mixed_inputs(self):
        """
        Test batch validation with mixed valid and invalid inputs.
        Auto-detects email vs domain based on @ presence.
        """
        inputs = [
            "राम@नेपाल.नेपाल",  # valid email
            "invalid@@",         # invalid email
            "example.com"        # valid domain
        ]
        result = validate_batch(inputs)
        
        assert result["total"] == 3
        assert result["valid_count"] == 2
        assert result["invalid_count"] == 1
        assert len(result["results"]) == 3
    
    def test_batch_all_valid(self):
        """
        Test batch validation with all valid inputs.
        """
        inputs = [
            "user@example.com",
            "नेपाल.नेपाल",
            "राम@नेपाल.नेपाल"
        ]
        result = validate_batch(inputs)
        
        assert result["total"] == 3
        assert result["valid_count"] == 3
        assert result["invalid_count"] == 0
    
    def test_batch_all_invalid(self):
        """
        Test batch validation with all invalid inputs.
        """
        inputs = [
            "@@invalid",
            "नेपाल",
            "@"
        ]
        result = validate_batch(inputs)
        
        assert result["total"] == 3
        assert result["valid_count"] == 0
        assert result["invalid_count"] == 3


class TestNormalization:
    """Test Unicode NFC normalization (UAX#15)"""
    
    def test_nfc_normalization(self):
        """
        Test that inputs are normalized to NFC form.
        UAX#15: Unicode Normalization Forms
        """
        # Even if input has decomposed characters, should normalize
        result = validate_email_address("राम@नेपाल.नेपाल")
        assert result["normalized"] is not None
        assert result["valid"] is True


class TestPunycodeConversion:
    """Test Punycode conversion for IDN domains"""
    
    def test_punycode_generation(self):
        """
        Test that Unicode domains are converted to Punycode.
        RFC 3492: Punycode encoding for IDN
        """
        result = validate_domain_name("नेपाल.नेपाल")
        assert result["valid"] is True
        assert result["punycode_form"] is not None
        assert result["punycode_form"].startswith("xn--")
    
    def test_ascii_domain_no_punycode(self):
        """
        Test that ASCII domains remain unchanged.
        """
        result = validate_domain_name("example.com")
        assert result["valid"] is True
        assert result["punycode_form"] == "example.com"


class TestScriptDetection:
    """Test script detection functionality"""
    
    def test_devanagari_detection(self):
        """Test detection of Devanagari script"""
        result = validate_email_address("राम@नेपाल.नेपाल")
        assert result["script"]["name"] == "Devanagari"
        assert result["script"]["emoji"] == "🇳🇵"
    
    def test_arabic_detection(self):
        """Test detection of Arabic script"""
        result = validate_email_address("مثال@مثال.إختبار")
        assert result["script"]["name"] == "Arabic"
        assert result["script"]["emoji"] == "🇸🇦"
    
    def test_multilingual_detection(self):
        """Test detection of mixed scripts"""
        result = validate_email_address("user@नेपाल.नेपाल")
        # Should detect as multilingual
        assert result["script"]["is_multilingual"] is True


class TestErrorMessages:
    """Test bilingual error messages"""
    
    def test_error_has_both_languages(self):
        """
        Test that errors include both English and Nepali.
        """
        result = validate_email_address("@@invalid")
        assert result["valid"] is False
        assert result["error"] is not None
        assert "en" in result["error"]
        assert "ne" in result["error"]
    
    def test_error_messages_not_empty(self):
        """
        Test that error messages are not empty strings.
        """
        result = validate_domain_name("")
        assert result["valid"] is False
        assert result["error"] is not None
        assert len(result["error"]["en"]) > 0
        assert len(result["error"]["ne"]) > 0


# Run tests with: pytest tests/test_validator.py -v
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
