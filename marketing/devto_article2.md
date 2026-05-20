# 4 Common Mistakes When Validating UK Fiscal Documents (VAT, NINO, UTR)

Building apps for the UK market? Here are the mistakes developers make most often with UK document validation.

---

## Mistake 1: Not handling both VAT algorithms

HMRC has two valid checksum algorithms for VAT numbers. Most implementations only check the old one:

```python
# WRONG — only checks old algorithm
def validate_vat(vat):
    total = sum(d * w for d, w in zip(digits, [8,7,6,5,4,3,2]))
    return int(vat[7:9]) == (97 - total % 97)

# CORRECT — checks both
def validate_vat(vat):
    total = sum(d * w for d, w in zip(digits, [8,7,6,5,4,3,2]))
    check = int(vat[7:9])
    return check == (97 - total % 97) or check == (97 - (total + 55) % 97)
```

The `+55` variant handles numbers where the old algorithm would produce a check digit of 0 or 97.

---

## Mistake 2: Forgetting to strip the GB prefix

UK VAT numbers are sometimes written with `GB` prefix, sometimes without. Always normalize:

```python
vat = vat.strip().upper().replace(" ", "")
if vat.startswith("GB"):
    vat = vat[2:]
```

---

## Mistake 3: Incomplete NINO invalid prefix rules

The most commonly missed NINO rules:

| Rule | Invalid values |
|------|---------------|
| First letter | D, F, I, Q, U, V |
| Second letter | D, F, I, **O**, Q, U, V |
| Full prefix | BG, GB, NK, KN, NT, TN, ZZ |
| Suffix | Must be A, B, C or D (not E-Z) |

Note: the second letter has **O** as invalid (not just the same list as the first letter).

---

## Mistake 4: Treating Company Numbers as always 8 digits

Standard company numbers are 8 digits, but there are 15+ prefix formats:

- `SC` + 6 digits → Scottish company
- `NI` + 6 digits → Northern Ireland company
- `OC` + 6 digits → Limited Liability Partnership
- `FC` + 6 digits → Overseas company
- `BR` + 6 digits → Branch of overseas company

A regex like `^\d{8}$` rejects all of these valid formats.

---

## Avoiding all of this

The [UK Document Validator API](https://rapidapi.com/Validatorapi/api/uk-document-validator) handles all edge cases automatically, including a `/validate/detect` endpoint that identifies the document type for you.

Free tier: 500 requests/month — [rapidapi.com/Validatorapi/api/uk-document-validator](https://rapidapi.com/Validatorapi/api/uk-document-validator)

---

*Interactive playground: [uk-validation-api.vercel.app/docs](https://uk-validation-api.vercel.app/docs)*
