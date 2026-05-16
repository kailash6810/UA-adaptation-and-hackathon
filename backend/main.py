# -*- coding: utf-8 -*-
"""
FastAPI Server for UA Validator
Provides REST API for email and domain validation
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

from validator import (
    validate_email_address,
    validate_domain_name,
    validate_batch,
    get_validation_info
)
from script_detector import get_script_examples


# FastAPI app initialization
app = FastAPI(
    title="UA Validator — Nepal 2026",
    description="UAReady Email and Domain Validation System conforming to SMTPUTF8, EAI, IDNA2008, UTS#46",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware - allow all origins for hackathon demo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class EmailValidationRequest(BaseModel):
    email: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "राम@नेपाल.नेपाल"
            }
        }


class DomainValidationRequest(BaseModel):
    domain: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "domain": "नेपाल.नेपाल"
            }
        }


class BatchValidationRequest(BaseModel):
    inputs: List[str]
    
    class Config:
        json_schema_extra = {
            "example": {
                "inputs": [
                    "राम@नेपाल.नेपाल",
                    "invalid@@",
                    "example.com"
                ]
            }
        }


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "UA Validator API — Nepal 2026",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "validate_email": "POST /api/validate/email",
            "validate_domain": "POST /api/validate/domain",
            "validate_batch": "POST /api/validate/batch",
            "health": "GET /api/health",
            "examples": "GET /api/examples"
        }
    }


@app.post("/api/validate/email")
async def validate_email_endpoint(request: EmailValidationRequest):
    """
    Validate an internationalized email address.
    
    Conforms to RFC 6531 (SMTPUTF8) and RFC 6532 (EAI).
    Supports Unicode characters in both local part and domain.
    
    Example:
        POST /api/validate/email
        {"email": "राम@नेपाल.नेपाल"}
    """
    try:
        result = validate_email_address(request.email)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/validate/domain")
async def validate_domain_endpoint(request: DomainValidationRequest):
    """
    Validate an internationalized domain name.
    
    Conforms to IDNA2008 (RFC 5891) and UTS#46.
    Converts Unicode domains to Punycode for DNS compatibility.
    
    Example:
        POST /api/validate/domain
        {"domain": "नेपाल.नेपाल"}
    """
    try:
        result = validate_domain_name(request.domain)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/validate/batch")
async def validate_batch_endpoint(request: BatchValidationRequest):
    """
    Validate multiple emails or domains in batch.
    
    Auto-detects whether each input is an email (contains @) or domain.
    Returns summary statistics and individual results.
    
    Example:
        POST /api/validate/batch
        {"inputs": ["राम@नेपाल.नेपाल", "invalid@@", "example.com"]}
    """
    try:
        result = validate_batch(request.inputs)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns API status and supported standards/scripts.
    """
    info = get_validation_info()
    
    return {
        "status": "ok",
        "project": "UA Validator Nepal 2026",
        "standards": [
            "SMTPUTF8 RFC6531",
            "EAI RFC6532",
            "IDNA2008 RFC5891",
            "UTS#46"
        ],
        "scripts_supported": [
            "Devanagari",
            "Arabic",
            "Chinese",
            "Cyrillic",
            "Tamil",
            "Latin"
        ],
        "team": "UA Hackathon Nepal 2026"
    }


@app.get("/api/examples")
async def get_examples():
    """
    Get example valid and invalid inputs for testing.
    
    Returns examples in multiple scripts to demonstrate
    internationalization support.
    """
    return {
        "valid_examples": [
            "राम@नेपाल.नेपाल",
            "مثال@مثال.إختبار",
            "用户@例子.广告",
            "user@example.com",
            "sita@क्यान.संगठन",
            "пример@пример.испытание",
            "test+tag@example.org",
            "नेपाल.नेपाल",
            "क्यान.संगठन",
            "example.com"
        ],
        "invalid_examples": [
            "राम@@नेपाल.नेपाल",
            "@नेपाल.नेपाल",
            "rаm@test.com",
            "user@",
            "plainaddress",
            "नेपाल",
            "-invalid.com",
            "invalid-.com",
            ""
        ],
        "script_examples": get_script_examples()
    }


@app.get("/api/info")
async def get_info():
    """
    Get detailed information about validation standards and capabilities.
    """
    return get_validation_info()


# Run with: uvicorn main:app --reload --port 8000
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
