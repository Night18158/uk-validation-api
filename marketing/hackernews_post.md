# Hacker News — Show HN Post

**Title:**
Show HN: Free REST API for UK VAT/NINO/Company Number/UTR validation (500 req/mo free)

**Body:**
I built a REST API for validating UK fiscal documents after struggling to find a clean solution for a project targeting the UK market.

It validates:
- VAT numbers — HMRC mod-97 algorithm (both old and new standard)
- NINO — format validation with all 15+ HMRC invalid prefix rules
- Companies House numbers — 15+ prefix types, returns company type (Ltd, PLC, LLP, Scottish...)
- UTR — HMRC checksum validation
- Auto-detect endpoint — pass any document, type is identified automatically

Tech: Python + FastAPI deployed on Vercel serverless.

Available on RapidAPI: https://rapidapi.com/Validatorapi/api/uk-document-validator
Live docs: https://uk-validation-api.vercel.app

---

**WHEN TO POST:** Tuesday or Wednesday morning (9-11am ET)
**NOTE:** Hacker News penalizes new accounts. Wait until you have karma or use an existing account.
