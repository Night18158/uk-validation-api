# UK Document Validator API

REST API for validating UK fiscal and identification documents: **VAT, NINO, Company Number and UTR**.

[![RapidAPI](https://img.shields.io/badge/RapidAPI-UK%20Document%20Validator-blue)](https://rapidapi.com/Validatorapi/api/uk-document-validator)
[![Live Docs](https://img.shields.io/badge/Docs-Interactive%20Playground-green)](https://uk-validation-api.vercel.app/docs)

## Available on RapidAPI

**Free tier: 500 requests/month** — [Subscribe here](https://rapidapi.com/Validatorapi/api/uk-document-validator)

| Plan | Requests/month | Price |
|------|---------------|-------|
| Basic | 500 | Free |
| Pro | 15,000 | $9/mo |
| Ultra | 100,000 | $29/mo |

---

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/validate/detect` | **Auto-detect** and validate any UK document |
| GET | `/validate/vat` | Validate a UK VAT number |
| GET | `/validate/nino` | Validate a National Insurance Number |
| GET | `/validate/company` | Validate a Companies House number + type |
| GET | `/validate/utr` | Validate a Unique Taxpayer Reference |

All endpoints accept a single query parameter: `value`

---

## Quick Start

### Python

```python
import requests

r = requests.get(
    'https://uk-document-validator1.p.rapidapi.com/validate/vat',
    params={'value': 'GB123456789'},
    headers={
        'X-RapidAPI-Key': 'YOUR_API_KEY',
        'X-RapidAPI-Host': 'uk-document-validator1.p.rapidapi.com'
    }
)
print(r.json())
# {'valid': True, 'type': 'VAT', 'country': 'GB', 'formatted': 'GB123 456 789'}
```

### JavaScript

```javascript
const r = await fetch(
  'https://uk-document-validator1.p.rapidapi.com/validate/nino?value=AB123456C',
  { headers: { 'X-RapidAPI-Key': 'YOUR_API_KEY', 'X-RapidAPI-Host': 'uk-document-validator1.p.rapidapi.com' } }
);
const data = await r.json();
// { valid: true, type: 'NINO', formatted: 'AB 12 34 56 C' }
```

---

## Response Examples

**VAT:**
```json
{ "input": "GB123456789", "valid": true, "type": "VAT", "country": "GB", "formatted": "GB123 456 789" }
```

**Company Number:**
```json
{ "input": "SC123456", "valid": true, "type": "COMPANY_NUMBER", "company_type": "Scottish company", "formatted": "SC123456" }
```

**NINO:**
```json
{ "input": "AB123456C", "valid": true, "type": "NINO", "formatted": "AB 12 34 56 C" }
```

---

## Tech Stack

- **Python** + **FastAPI**
- Deployed on **Vercel** (serverless)
- Hosted on **RapidAPI** marketplace

## Interactive Docs

Full API documentation and playground: [uk-validation-api.vercel.app/docs](https://uk-validation-api.vercel.app/docs)
