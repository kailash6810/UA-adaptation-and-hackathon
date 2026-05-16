# 🚀 Quick Start Guide

## Step-by-Step Instructions

### 1. Install Dependencies

Open a terminal and navigate to the backend directory:

```bash
cd ua-validator/backend
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed fastapi-0.111.0 uvicorn-0.29.0 idna-3.7 email-validator-2.1.1 ...
```

---

### 2. Start the API Server

```bash
uvicorn main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

✅ **API is now running!**

- API Base: `http://localhost:8000`
- Interactive Docs: `http://localhost:8000/docs`
- Alternative Docs: `http://localhost:8000/redoc`

---

### 3. Open the Browser Demo

**Option A: Direct File Open**
- Navigate to `ua-validator/frontend/`
- Double-click `index.html`
- Your default browser will open the demo

**Option B: Local Server (Recommended)**

Open a **new terminal** window:

```bash
cd ua-validator/frontend
python -m http.server 3000
```

Then open your browser to: `http://localhost:3000`

---

### 4. Test the System

#### Browser Demo
1. Type `राम@नेपाल.नेपाल` in the input field
2. Click **Validate**
3. See the validation result with script detection and Punycode conversion

#### Try Different Scripts
Click the script chips to auto-fill examples:
- 🇳🇵 Devanagari
- 🇸🇦 Arabic
- 🇨🇳 Chinese
- 🇷🇺 Cyrillic
- 🇮🇳 Tamil

#### Run Test Suite
Click **▶ Run All Tests** to see all 24 test cases execute

---

### 5. Try the CLI

Open a terminal in the `backend` directory:

```bash
# Validate an email
python cli.py validate email "राम@नेपाल.नेपाल"

# Validate a domain
python cli.py validate domain "नेपाल.नेपाल"

# Run built-in tests
python cli.py test

# Show examples
python cli.py examples

# Batch validation from file
python cli.py batch inputs.txt
```

---

### 6. Run Pytest Tests

```bash
cd backend
pytest tests/test_validator.py -v
```

**Expected:** All 24 tests should pass ✅

---

### 7. Test the API with cURL

```bash
# Validate email
curl -X POST "http://localhost:8000/api/validate/email" \
  -H "Content-Type: application/json" \
  -d "{\"email\": \"राम@नेपाल.नेपाल\"}"

# Validate domain
curl -X POST "http://localhost:8000/api/validate/domain" \
  -H "Content-Type: application/json" \
  -d "{\"domain\": \"नेपाल.नेपाल\"}"

# Health check
curl http://localhost:8000/api/health

# Get examples
curl http://localhost:8000/api/examples
```

---

## 🎯 What to Show Judges

1. **Browser Demo** — Beautiful UI with real-time validation
2. **Interactive API Docs** — `http://localhost:8000/docs` (auto-generated Swagger UI)
3. **CLI Tool** — Professional command-line interface with colors
4. **Test Suite** — 24 comprehensive tests covering all standards
5. **Bilingual Errors** — English + Nepali error messages
6. **Script Detection** — Automatic detection of 6 writing scripts
7. **Security Features** — Homograph attack detection

---

## 🐛 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "Port already in use"
Change the port:
```bash
uvicorn main:app --reload --port 8001
```

Then update `API_BASE` in `frontend/app.js` to `http://localhost:8001/api`

### CORS errors in browser
Make sure the API server is running on `http://localhost:8000`

### Tests failing
Make sure the API server is running before running frontend tests

---

## 📊 Demo Script for Judges

**1. Introduction (30 seconds)**
> "This is UA Validator, a production-ready system for validating internationalized email addresses and domain names. It implements RFC 6531, RFC 6532, IDNA2008, and UTS#46."

**2. Browser Demo (1 minute)**
> "Let me show you validation in action. Here's a Nepali email address..."
> - Type `राम@नेपाल.नेपाल`
> - Show the result with script detection, Punycode conversion
> - Click different script examples
> - Show an invalid email with bilingual error messages

**3. Test Suite (30 seconds)**
> "We have comprehensive test coverage..."
> - Click "Run All Tests"
> - Show 24 tests passing with different scripts

**4. API Documentation (30 seconds)**
> "The system provides a REST API with auto-generated documentation..."
> - Open `http://localhost:8000/docs`
> - Show the interactive Swagger UI
> - Execute a test request

**5. CLI Tool (30 seconds)**
> "For developers, we have a command-line interface..."
> - Run `python cli.py test`
> - Show colored output with pass/fail indicators

**6. Nepal Relevance (30 seconds)**
> "This is especially important for Nepal, which has the .नेपाल TLD. Our system validates real Nepali domains like क्यान.संगठन"

**Total: ~4 minutes**

---

## 🎉 Success!

You now have a fully functional UA Validator system running!

**Next Steps:**
- Explore the API documentation
- Try different Unicode scripts
- Run the test suite
- Read the full README.md for architecture details

---

**Made for UA Adaptation Hackathon Nepal 2026 🇳🇵**
