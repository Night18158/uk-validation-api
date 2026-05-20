import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse, HTMLResponse, Response
from validators.vat import validate_vat
from validators.nino import validate_nino
from validators.company import validate_company
from validators.utr import validate_utr
from validators.detect import detect_and_validate
from landing import LANDING_HTML

app = FastAPI(
    title="UK Document Validator API",
    description=(
        "Complete validation suite for UK fiscal and identification documents. "
        "Supports VAT, NINO, Company Number and UTR validation with detailed responses."
    ),
    version="1.0.0",
    docs_url="/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/", include_in_schema=False)
def landing():
    return HTMLResponse(content=LANDING_HTML)


@app.get("/robots.txt", include_in_schema=False)
def robots():
    return PlainTextResponse("User-agent: *\nAllow: /\nSitemap: https://uk-validation-api.vercel.app/sitemap.xml")


@app.get("/sitemap.xml", include_in_schema=False)
def sitemap():
    content = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://uk-validation-api.vercel.app/</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/docs</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/validate/vat</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/validate/nino</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/validate/company</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/validate/utr</loc></url>
  <url><loc>https://uk-validation-api.vercel.app/validate/detect</loc></url>
</urlset>"""
    return Response(content=content, media_type="application/xml")


@app.get("/google25b98c811de9abe4.html", include_in_schema=False)
def google_verify():
    return PlainTextResponse("google-site-verification: google25b98c811de9abe4.html")


@app.get("/health", tags=["Status"])
def health():
    return {"status": "ok", "version": "1.0.0"}


@app.get("/validate/detect", tags=["Validation"],
         summary="Auto-detect and validate any UK document")
def detect_endpoint(
    value: str = Query(..., description="Any UK document: VAT, NINO, UTR or Company Number. Type is detected automatically.")
):
    return detect_and_validate(value)


@app.get("/validate/vat", tags=["Validation"],
         summary="Validate a UK VAT number")
def vat_endpoint(
    value: str = Query(..., description="VAT number to validate. Example: GB123456789")
):
    """Validates a UK VAT number using the HMRC mod-97 algorithm. GB prefix is optional."""
    return validate_vat(value)


@app.get("/validate/nino", tags=["Validation"],
         summary="Validate a UK National Insurance Number")
def nino_endpoint(
    value: str = Query(..., description="NINO to validate. Example: AB123456C")
):
    """Validates a UK National Insurance Number (NINO). Checks format and invalid prefix rules."""
    return validate_nino(value)


@app.get("/validate/company", tags=["Validation"],
         summary="Validate a UK Companies House number")
def company_endpoint(
    value: str = Query(..., description="Company number to validate. Example: 00000006 or SC123456")
):
    """Validates a UK company registration number. Returns company type (Ltd, PLC, LLP, Scottish, etc.)"""
    return validate_company(value)


@app.get("/validate/utr", tags=["Validation"],
         summary="Validate a UK Unique Taxpayer Reference")
def utr_endpoint(
    value: str = Query(..., description="UTR to validate. Example: 1234567890")
):
    """Validates a UK UTR (Unique Taxpayer Reference) used for Self Assessment tax returns."""
    return validate_utr(value)
