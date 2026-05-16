# -*- coding: utf-8 -*-
"""
Command Line Interface for UA Validator
Provides terminal-based validation with colored output
"""

import argparse
import sys
from pathlib import Path

from validator import validate_email_address, validate_domain_name, validate_batch
from script_detector import get_script_examples


# ANSI color codes
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def print_success(message):
    """Print success message in green"""
    print(f"{Colors.GREEN}✅ {message}{Colors.RESET}")


def print_error(message):
    """Print error message in red"""
    print(f"{Colors.RED}❌ {message}{Colors.RESET}")


def print_info(message):
    """Print info message in blue"""
    print(f"{Colors.BLUE}🔵 {message}{Colors.RESET}")


def print_header(message):
    """Print header in bold cyan"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}{message}{Colors.RESET}")


def print_separator():
    """Print separator line"""
    print(f"{Colors.BLUE}{'─' * 60}{Colors.RESET}")


def format_validation_result(result, input_type):
    """
    Format validation result for terminal output.
    
    Args:
        result: Validation result dictionary
        input_type: "email" or "domain"
    """
    print_separator()
    
    if result["valid"]:
        print_success(f"VALID {input_type.upper()}")
    else:
        print_error(f"INVALID {input_type.upper()}")
    
    print_separator()
    
    # Basic info
    print(f"{Colors.BOLD}Input:{Colors.RESET}       {result['input']}")
    print(f"{Colors.BOLD}Normalized:{Colors.RESET}  {result['normalized']}")
    
    # Type-specific info
    if input_type == "email":
        print(f"{Colors.BOLD}Local Part:{Colors.RESET}  {result['local_part']}")
        print(f"{Colors.BOLD}Domain:{Colors.RESET}      {result['domain']}")
        if result['punycode_domain']:
            print_info(f"Punycode:    {result['punycode_domain']}")
    else:  # domain
        print(f"{Colors.BOLD}Unicode:{Colors.RESET}     {result['unicode_form']}")
        if result['punycode_form']:
            print_info(f"Punycode:    {result['punycode_form']}")
        if result['labels']:
            print(f"{Colors.BOLD}Labels:{Colors.RESET}      {', '.join(result['labels'])}")
    
    # Script info
    if result['script']:
        script = result['script']
        multilingual = " (multilingual)" if script.get('is_multilingual') else ""
        print_info(f"Script:      {script['emoji']} {script['name']}{multilingual}")
    
    # Standard
    print_info(f"Standard:    {result['standard']}")
    
    # Error if invalid
    if not result["valid"] and result["error"]:
        print_separator()
        print_error("ERROR:")
        error = result["error"]
        print(f"  EN: {error['en']}")
        print(f"  NE: {error['ne']}")
    
    print_separator()


def validate_command(args):
    """Handle validate subcommand"""
    input_type = args.type
    value = args.value
    
    if input_type == "email":
        result = validate_email_address(value)
        format_validation_result(result, "email")
    elif input_type == "domain":
        result = validate_domain_name(value)
        format_validation_result(result, "domain")
    else:
        print_error(f"Unknown type: {input_type}")
        sys.exit(1)
    
    # Exit with appropriate code
    sys.exit(0 if result["valid"] else 1)


def batch_command(args):
    """Handle batch subcommand"""
    file_path = Path(args.file)
    
    if not file_path.exists():
        print_error(f"File not found: {file_path}")
        sys.exit(1)
    
    # Read inputs from file
    with open(file_path, 'r', encoding='utf-8') as f:
        inputs = [line.strip() for line in f if line.strip()]
    
    if not inputs:
        print_error("No inputs found in file")
        sys.exit(1)
    
    print_header(f"BATCH VALIDATION — {len(inputs)} inputs")
    
    # Validate batch
    result = validate_batch(inputs)
    
    # Print summary
    print_separator()
    print(f"{Colors.BOLD}Total:{Colors.RESET}       {result['total']}")
    print_success(f"Valid:       {result['valid_count']}")
    print_error(f"Invalid:     {result['invalid_count']}")
    print_separator()
    
    # Print individual results
    for item in result['results']:
        status = "✅" if item['valid'] else "❌"
        input_type = item['type'].upper()
        print(f"{status} [{input_type:6}] {item['input']}")
        
        if not item['valid'] and item['details']['error']:
            error = item['details']['error']
            print(f"   {Colors.RED}→ {error['en']}{Colors.RESET}")
    
    print_separator()
    
    # Exit with appropriate code
    sys.exit(0 if result['invalid_count'] == 0 else 1)


def test_command(args):
    """Handle test subcommand - run built-in test suite"""
    print_header("RUNNING BUILT-IN TEST SUITE")
    
    # Test cases
    test_cases = [
        # Valid emails
        ("राम@नेपाल.नेपाल", "email", True, "Devanagari EAI email"),
        ("user@example.com", "email", True, "ASCII email"),
        ("مثال@مثال.إختبار", "email", True, "Arabic EAI email"),
        ("用户@例子.广告", "email", True, "Chinese EAI email"),
        ("пример@пример.испытание", "email", True, "Cyrillic EAI email"),
        ("sita.devi@क्यान.संगठन", "email", True, "ASCII local + IDN domain"),
        ("user+tag@example.org", "email", True, "Plus addressing"),
        
        # Invalid emails
        ("राम@@नेपाल.नेपाल", "email", False, "Double @ symbol"),
        ("@नेपाल.नेपाल", "email", False, "Empty local part"),
        ("रामनेपाल.नेपाल", "email", False, "Missing @ symbol"),
        ("ram@", "email", False, "Empty domain"),
        ("ram@नेपाल", "email", False, "No TLD"),
        
        # Valid domains
        ("नेपाल.नेपाल", "domain", True, "Devanagari IDN"),
        ("क्यान.संगठन", "domain", True, "Nepal IDN domain"),
        ("example.com", "domain", True, "ASCII domain"),
        ("مثال.إختبار", "domain", True, "Arabic IDN"),
        ("例子.广告", "domain", True, "Chinese IDN"),
        
        # Invalid domains
        ("नेपाल", "domain", False, "No TLD"),
        ("-नेपाल.नेपाल", "domain", False, "Starts with hyphen"),
        ("", "domain", False, "Empty string"),
    ]
    
    passed = 0
    failed = 0
    
    print_separator()
    print(f"{Colors.BOLD}{'#':<4} {'Type':<8} {'Input':<30} {'Expected':<10} {'Result':<10} {'Status'}{Colors.RESET}")
    print_separator()
    
    for i, (input_val, input_type, expected, description) in enumerate(test_cases, 1):
        # Run validation
        if input_type == "email":
            result = validate_email_address(input_val)
        else:
            result = validate_domain_name(input_val)
        
        actual = result["valid"]
        success = actual == expected
        
        if success:
            passed += 1
            status = f"{Colors.GREEN}✅ PASS{Colors.RESET}"
        else:
            failed += 1
            status = f"{Colors.RED}❌ FAIL{Colors.RESET}"
        
        # Truncate input for display
        display_input = input_val[:28] + ".." if len(input_val) > 30 else input_val
        expected_str = "VALID" if expected else "INVALID"
        actual_str = "VALID" if actual else "INVALID"
        
        print(f"{i:<4} {input_type:<8} {display_input:<30} {expected_str:<10} {actual_str:<10} {status}")
    
    print_separator()
    
    # Summary
    total = passed + failed
    print(f"\n{Colors.BOLD}SUMMARY:{Colors.RESET}")
    print_success(f"Passed: {passed}/{total}")
    if failed > 0:
        print_error(f"Failed: {failed}/{total}")
    
    print_separator()
    
    # Exit with appropriate code
    sys.exit(0 if failed == 0 else 1)


def examples_command(args):
    """Handle examples subcommand"""
    print_header("EXAMPLE INPUTS")
    
    print(f"\n{Colors.GREEN}{Colors.BOLD}✅ VALID EXAMPLES:{Colors.RESET}")
    print_separator()
    
    valid_examples = [
        ("राम@नेपाल.नेपाल", "Devanagari email"),
        ("مثال@مثال.إختبار", "Arabic email"),
        ("用户@例子.广告", "Chinese email"),
        ("user@example.com", "ASCII email"),
        ("sita@क्यान.संगठन", "Mixed script email"),
        ("नेपाल.नेपाल", "Devanagari domain"),
        ("example.com", "ASCII domain"),
    ]
    
    for example, description in valid_examples:
        print(f"  {Colors.GREEN}✓{Colors.RESET} {example:<35} — {description}")
    
    print(f"\n{Colors.RED}{Colors.BOLD}❌ INVALID EXAMPLES:{Colors.RESET}")
    print_separator()
    
    invalid_examples = [
        ("राम@@नेपाल.नेपाल", "Double @ symbol"),
        ("@नेपाल.नेपाल", "Empty local part"),
        ("ram@", "Empty domain"),
        ("नेपाल", "No TLD"),
        ("-invalid.com", "Starts with hyphen"),
    ]
    
    for example, description in invalid_examples:
        print(f"  {Colors.RED}✗{Colors.RESET} {example:<35} — {description}")
    
    print_separator()
    
    print(f"\n{Colors.BLUE}{Colors.BOLD}🌐 SCRIPT EXAMPLES:{Colors.RESET}")
    print_separator()
    
    script_examples = get_script_examples()
    for script, example in script_examples.items():
        print(f"  {script:<15} → {example}")
    
    print_separator()


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="UA Validator CLI — Email and Domain Validation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py validate email "राम@नेपाल.नेपाल"
  python cli.py validate domain "नेपाल.नेपाल"
  python cli.py batch inputs.txt
  python cli.py test
  python cli.py examples

UA Adaptation Hackathon Nepal 2026
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Validate command
    validate_parser = subparsers.add_parser('validate', help='Validate email or domain')
    validate_parser.add_argument('type', choices=['email', 'domain'], help='Type of input')
    validate_parser.add_argument('value', help='Email or domain to validate')
    validate_parser.set_defaults(func=validate_command)
    
    # Batch command
    batch_parser = subparsers.add_parser('batch', help='Validate batch from file')
    batch_parser.add_argument('file', help='File with inputs (one per line)')
    batch_parser.set_defaults(func=batch_command)
    
    # Test command
    test_parser = subparsers.add_parser('test', help='Run built-in test suite')
    test_parser.set_defaults(func=test_command)
    
    # Examples command
    examples_parser = subparsers.add_parser('examples', help='Show example inputs')
    examples_parser.set_defaults(func=examples_command)
    
    # Parse arguments
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Execute command
    args.func(args)


if __name__ == "__main__":
    main()
