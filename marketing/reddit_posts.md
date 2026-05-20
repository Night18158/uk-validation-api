# Reddit Posts — UK Document Validator

---

## POST 1 — r/webdev (Saturday only)

**Title:**
I built a free REST API to validate UK VAT numbers, NINO, Company Numbers and UTR

**Body:**
Been working on a project that needed UK document validation and couldn't find a clean, well-documented API. So I built one.

**UK Document Validator** — free for up to 500 requests/month:

- `/validate/vat` — validates UK VAT numbers using HMRC's mod-97 algorithm
- `/validate/nino` — validates National Insurance Numbers (all HMRC invalid prefix rules)
- `/validate/company` — validates Companies House numbers, returns company type (Ltd, PLC, Scottish, LLP...)
- `/validate/utr` — validates Unique Taxpayer References
- `/validate/detect` — pass any document, type is detected automatically

Example response for a Company Number:

    {
      "input": "SC123456",
      "valid": true,
      "type": "COMPANY_NUMBER",
      "company_type": "Scottish company"
    }

Available on RapidAPI: https://rapidapi.com/Validatorapi/api/uk-document-validator

Happy to answer questions or add endpoints if something's missing.

---

## POST 2 — r/learnprogramming

**Title:**
How UK VAT number validation works (HMRC algorithm explained) + free API

**Body:**
A lot of people building apps for the UK market ask about VAT validation, so here's a quick breakdown.

**UK VAT validation algorithm:**
1. Take digits 1-7 of the VAT number (strip the GB prefix first)
2. Multiply each by weights: 8, 7, 6, 5, 4, 3, 2
3. Sum the results
4. Check digits (positions 8-9) should equal: 97 - (sum % 97)
5. If that fails, also try: 97 - ((sum + 55) % 97)  ← new HMRC algorithm

```python
def validate_uk_vat(vat):
    vat = vat.replace('GB', '').replace(' ', '')
    digits = [int(d) for d in vat[:7]]
    weights = [8, 7, 6, 5, 4, 3, 2]
    total = sum(d * w for d, w in zip(digits, weights))
    check = int(vat[7:9])
    return check == (97 - total % 97) or check == (97 - (total + 55) % 97)
```

NINO validation is format-based (no checksum) but has 15+ invalid prefix rules.
UTR uses a separate checksum with weights 2,1,9,8,7,6,5,4,3,2.

If you just need it to work: https://rapidapi.com/Validatorapi/api/uk-document-validator

---

## POST 3 — r/Python

**Title:**
Free API for UK VAT/NINO/Company/UTR validation — Python example

**Body:**
Quick share — built a REST API for UK document validation, useful for fintech, HR, or e-commerce apps targeting the UK.

```python
import requests

def validate_uk_doc(doc_type, value, api_key):
    url = f"https://uk-document-validator1.p.rapidapi.com/validate/{doc_type}"
    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": "uk-document-validator1.p.rapidapi.com"
    }
    return requests.get(url, params={"value": value}, headers=headers).json()

print(validate_uk_doc("vat", "GB123456789", "YOUR_KEY"))
print(validate_uk_doc("nino", "AB123456C", "YOUR_KEY"))
print(validate_uk_doc("company", "SC123456", "YOUR_KEY"))
```

Free tier: 500 req/month. https://rapidapi.com/Validatorapi/api/uk-document-validator

---

## RULES
- r/webdev: Saturday only
- r/learnprogramming: any day, educational focus
- r/Python: check AI content rules before posting
- Wait 3-4 days between posts in different subreddits
