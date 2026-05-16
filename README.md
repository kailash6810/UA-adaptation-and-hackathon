# UA Validator — Nepal 2026

> **UAReady Email & Domain Validation System**  
> Universal Acceptance validation for internationalized email addresses and domain names

![UA Validator](https://img.shields.io/badge/UA-Ready-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9+-3776ab?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi)

---

## 🌐 Standards Implemented

This project implements the following international standards for email and domain validation:

| Standard | Description | Purpose |
|----------|-------------|---------|
| **RFC 6531** | SMTP Extension for Internationalized Email (SMTPUTF8) | Allows Unicode characters in email addresses |
| **RFC 6532** | Internationalized Email Headers (EAI) | Enables non-ASCII characters in email headers |
| **RFC 5891** | Internationalized Domain Names in Applications (IDNA2008) | Converts Unicode domains to Punycode for DNS |
| **UTS#46** | Unicode IDNA Compatibility Processing | Ensures consistent Unicode domain handling |
| **UAX#15** | Unicode Normalization Forms (NFC) | Normalizes Unicode text for consistent comparison |

---

## 🔤 Scripts Supported

The validator supports the following writing scripts:

| Script | Example Email | Example Domain | Emoji |
|--------|---------------|----------------|-------|
| **Devanagari** (Nepali) | राम@नेपाल.नेपाल | क्यान.संगठन | 🇳🇵 |
| **Arabic** | مثال@مثال.إختبار | مثال.إختبار | 🇸🇦 |
| **Chinese/CJK** | 用户@例子.广告 | 例子.广告 | 🇨🇳 |
| **Cyrillic** (Russian) | пример@пример.испытание | пример.испытание | 🇷🇺 |
| **Tamil** (Indian) | பயனர்@உதாரணம்.இந்தியா | உதாரணம்.இந்தியா | 🇮🇳 |
| **Latin/ASCII** | user@example.com | example.com | 🌐 |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ua-validator.git
   cd ua-validator
   ```

2. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Start the API server**
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   
   The API will be available at `http://localhost:8000`
   
   Interactive API docs: `http://localhost:8000/docs`

4. **Open the browser demo**
   
   Open `frontend/index.html` in your web browser, or use a local server:
   ```bash
   cd ../frontend
   python -m http.server 3000
   ```
   
   Then visit `http://localhost:3000`

---

## 📡 API Reference

### Base URL
```
http://localhost:8000/api
```

### Endpoints

#### 1. Validate Email
**POST** `/api/validate/email`

Validates an internationalized email address.

**Request:**
```json
{
  "email": "राम@नेपाल.नेपाल"
}
```

**Response:**
```json
{
  "valid": true,
  "input": "राम@नेपाल.नेपाल",
  "normalized": "राम@नेपाल.नेपाल",
  "local_part": "राम",
  "domain": "नेपाल.नेपाल",
  "punycode_domain": "xn--l2ber8dy.xn--l2ber8dy",
  "script": {
    "name": "Devanagari",
    "emoji": "🇳🇵",
    "is_multilingual": false
  },
  "standard": "RFC6531 SMTPUTF8 + RFC6532 EAI",
  "error": null
}
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/api/validate/email" \
  -H "Content-Type: application/json" \
  -d '{"email": "राम@नेपाल.नेपाल"}'
```

---

#### 2. Validate Domain
**POST** `/api/validate/domain`

Validates an internationalized domain name.

**Request:**
```json
{
  "domain": "नेपाल.नेपाल"
}
```

**Response:**
```json
{
  "valid": true,
  "input": "नेपाल.नेपाल",
  "normalized": "नेपाल.नेपाल",
  "unicode_form": "नेपाल.नेपाल",
  "punycode_form": "xn--l2ber8dy.xn--l2ber8dy",
  "labels": ["नेपाल", "नेपाल"],
  "script": {
    "name": "Devanagari",
    "emoji": "🇳🇵",
    "is_multilingual": false
  },
  "standard": "IDNA2008 (RFC5891) + UTS#46",
  "error": null
}
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/api/validate/domain" \
  -H "Content-Type: application/json" \
  -d '{"domain": "नेपाल.नेपाल"}'
```

---

#### 3. Batch Validation
**POST** `/api/validate/batch`

Validates multiple emails or domains in one request.

**Request:**
```json
{
  "inputs": [
    "राम@नेपाल.नेपाल",
    "invalid@@",
    "example.com"
  ]
}
```

**Response:**
```json
{
  "total": 3,
  "valid_count": 2,
  "invalid_count": 1,
  "results": [
    {
      "input": "राम@नेपाल.नेपाल",
      "type": "email",
      "valid": true,
      "details": { ... }
    },
    ...
  ]
}
```

---

#### 4. Health Check
**GET** `/api/health`

Returns API status and capabilities.

**Response:**
```json
{
  "status": "ok",
  "project": "UA Validator Nepal 2026",
  "standards": ["SMTPUTF8 RFC6531", "EAI RFC6532", "IDNA2008 RFC5891", "UTS#46"],
  "scripts_supported": ["Devanagari", "Arabic", "Chinese", "Cyrillic", "Tamil", "Latin"],
  "team": "UA Hackathon Nepal 2026"
}
```

---

#### 5. Get Examples
**GET** `/api/examples`

Returns example valid and invalid inputs for testing.

---

## 🖥️ CLI Usage

The validator includes a powerful command-line interface.

### Validate Email
```bash
python cli.py validate email "राम@नेपाल.नेपाल"
```

**Output:**
```
✅ VALID EMAIL
────────────────────────────────────────────────────────────
Input:       राम@नेपाल.नेपाल
Normalized:  राम@नेपाल.नेपाल
Local Part:  राम
Domain:      नेपाल.नेपाल
🔵 Punycode:    xn--l2ber8dy.xn--l2ber8dy
🔵 Script:      🇳🇵 Devanagari
🔵 Standard:    RFC6531 SMTPUTF8 + RFC6532 EAI
────────────────────────────────────────────────────────────
```

### Validate Domain
```bash
python cli.py validate domain "नेपाल.नेपाल"
```

### Batch Validation from File
Create a file `inputs.txt`:
```
राम@नेपाल.नेपाल
user@example.com
invalid@@
नेपाल.नेपाल
```

Run batch validation:
```bash
python cli.py batch inputs.txt
```

### Run Built-in Test Suite
```bash
python cli.py test
```

**Output:**
```
RUNNING BUILT-IN TEST SUITE
────────────────────────────────────────────────────────────
#    Type     Input                          Expected   Result     Status
────────────────────────────────────────────────────────────
1    email    राम@नेपाल.नेपाल                VALID      VALID      ✅ PASS
2    email    user@example.com               VALID      VALID      ✅ PASS
...
────────────────────────────────────────────────────────────
SUMMARY:
✅ Passed: 24/24
────────────────────────────────────────────────────────────
```

### Show Examples
```bash
python cli.py examples
```

---

## 🧪 Test Suite

Run the pytest test suite:

```bash
cd backend
pytest tests/test_validator.py -v
```

**Expected Output:**
```
tests/test_validator.py::TestValidEmails::test_devanagari_email PASSED
tests/test_validator.py::TestValidEmails::test_ascii_email PASSED
tests/test_validator.py::TestValidEmails::test_arabic_email PASSED
...
======================== 24 passed in 2.34s =========================
```

### Test Coverage

The test suite covers:
- ✅ 7 valid email test cases (Devanagari, Arabic, Chinese, Cyrillic, ASCII, mixed, plus addressing)
- ❌ 5 invalid email test cases (double @, empty local, missing @, empty domain, no TLD)
- ✅ 5 valid domain test cases (Devanagari, Arabic, Chinese, ASCII, Nepal's क्यान.संगठन)
- ❌ 5 invalid domain test cases (no TLD, hyphen issues, empty, too long, mixed scripts)
- 🔄 Unicode NFC normalization tests
- 🔤 Script detection tests
- 🌐 Punycode conversion tests
- 🌍 Bilingual error message tests

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Browser)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  index.html  │  │   style.css  │  │    app.js    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTP/JSON
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend (Python)                   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                       main.py                         │   │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐     │   │
│  │  │ POST /email│  │POST /domain│  │ POST /batch│     │   │
│  │  └────────────┘  └────────────┘  └────────────┘     │   │
│  └──────────────────────────┬───────────────────────────┘   │
│                             ▼                                │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                    validator.py                       │   │
│  │  • validate_email_address()                          │   │
│  │  • validate_domain_name()                            │   │
│  │  • validate_batch()                                  │   │
│  └──────────────────────────┬───────────────────────────┘   │
│                             ▼                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │normalizer.py │  │script_detector│  │error_messages│      │
│  │• NFC norm    │  │• Script detect│  │• EN/NE errors│      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                             ▼                                │
│  ┌──────────────────────────────────────────────────────┐   │
│  │           External Libraries                          │   │
│  │  • idna (IDNA2008, Punycode)                         │   │
│  │  • email-validator (RFC validation)                  │   │
│  │  • unicodedata (NFC normalization)                   │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🇳🇵 Nepal Relevance

### Why This Matters for Nepal

Nepal has its own internationalized domain name (IDN) TLD: **.नेपाल** (Devanagari script)

**Real-world examples:**
- `क्यान.संगठन` — Computer Association of Nepal (CAN)
- `नेपाल.सरकार` — Nepal Government (potential)
- `राम@नेपाल.नेपाल` — Nepali email addresses

### Digital Identity in Nepali

Universal Acceptance enables:
- 📧 **Email addresses in Devanagari** — Users can have emails like `राम@नेपाल.नेपाल`
- 🌐 **Nepali domain names** — Websites can use `.नेपाल` TLD
- 🔤 **Native script communication** — No need to transliterate to Latin alphabet
- 🌍 **Digital inclusion** — Non-English speakers can participate fully online
- 🏛️ **Cultural preservation** — Promotes use of Nepali script in digital spaces

### Current Challenges

1. Many systems reject non-ASCII email addresses
2. Forms often don't accept Unicode domain names
3. Email servers may not support SMTPUTF8
4. Lack of awareness about UA standards

**This validator helps developers build UA-ready systems!**

---

## ⚙️ Features

✅ **Full Unicode Support**
- Validates emails and domains in any script
- Proper NFC normalization
- Handles composed and decomposed characters

✅ **Security**
- Detects mixed-script homograph attacks
- Validates against UTS#46 security guidelines
- Prevents domain spoofing

✅ **Standards Compliant**
- RFC 6531 (SMTPUTF8)
- RFC 6532 (EAI)
- RFC 5891 (IDNA2008)
- UTS#46 (Unicode IDNA)

✅ **Developer Friendly**
- REST API with OpenAPI/Swagger docs
- Command-line interface
- Comprehensive test suite
- Bilingual error messages (English + Nepali)

✅ **Production Ready**
- Batch validation support
- Real-time validation
- Detailed error reporting
- Punycode conversion

---

## 🚧 Known Limitations

1. **Email Deliverability**: This validator checks format compliance but does not verify if an email address actually exists or can receive mail.

2. **DNS Resolution**: Domain validation does not perform DNS lookups to check if domains are registered.

3. **Script Coverage**: While we support 6 major scripts, there are 100+ Unicode scripts. Additional scripts can be added to `script_detector.py`.

4. **Local Part Validation**: Some edge cases in local part validation may differ from specific email server implementations.

5. **SMTPUTF8 Server Support**: Even if an email is valid, the receiving mail server must support SMTPUTF8 to accept it.

6. **Browser Compatibility**: Frontend requires modern browser with ES6+ support.

---

## 📚 Resources

### Standards Documents
- [RFC 6531 - SMTPUTF8](https://www.rfc-editor.org/rfc/rfc6531.html)
- [RFC 6532 - Internationalized Email Headers](https://www.rfc-editor.org/rfc/rfc6532.html)
- [RFC 5891 - IDNA2008](https://www.rfc-editor.org/rfc/rfc5891.html)
- [UTS#46 - Unicode IDNA Compatibility](https://unicode.org/reports/tr46/)
- [UAX#15 - Unicode Normalization](https://unicode.org/reports/tr15/)

### Universal Acceptance
- [ICANN Universal Acceptance](https://uasg.tech/)
- [UA Readiness Report](https://uasg.tech/ua-readiness/)
- [EAI Resources](https://www.icann.org/eai)

### Nepal IDN
- [.नेपाल Registry](https://nic.net.np/)
- [CAN Federation Nepal](https://can.org.np/)

---

## 🏆 Hackathon Info

**Event:** UA Adaptation Hackathon Nepal 2026  
**Date:** May 16, 2026  
**Location:** Kathmandu, Nepal  
**Organizers:** ICANN, UNESCO, CAN Federation

**Project Goal:** Build a production-ready validation system that helps developers implement Universal Acceptance in their applications, with special focus on Nepali digital identity.

---

## 📄 License

MIT License - feel free to use this in your projects!

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Add more script support
- Improve homograph detection
- Add more test cases
- Enhance CLI features
- Improve documentation

---

## 👥 Team

Built with ❤️ for UA Adaptation Hackathon Nepal 2026

---

## 🙏 Acknowledgments

- ICANN Universal Acceptance Steering Group (UASG)
- Computer Association of Nepal (CAN)
- Python `idna` library maintainers
- FastAPI framework
- All contributors to Unicode standards

---

**Made in Nepal 🇳🇵 | Universal Acceptance Ready 🌐**
