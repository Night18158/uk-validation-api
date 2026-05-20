# Stack Overflow — Answer Templates

Search terms: "validate VAT number javascript", "UK VAT validation python", "NINO validation", "validate company number UK"

---

## ANSWER 1 — UK VAT validation in Python/JavaScript

**Use when:** "How to validate UK VAT number" / "VAT number validation algorithm"

---

UK VAT numbers use HMRC's mod-97 checksum. Here's the implementation:

**Python:**
```python
def validate_uk_vat(vat: str) -> bool:
    vat = vat.strip().upper().replace(" ", "")
    if vat.startswith("GB"):
        vat = vat[2:]
    if len(vat) not in (9, 12) or not vat.isdigit():
        return False
    digits = [int(d) for d in vat[:7]]
    total = sum(d * w for d, w in zip(digits, [8,7,6,5,4,3,2]))
    check = int(vat[7:9])
    return check == (97 - total % 97) or check == (97 - (total + 55) % 97)
```

**JavaScript:**
```javascript
function validateUKVAT(vat) {
  vat = vat.replace(/\s/g,'').toUpperCase().replace(/^GB/,'');
  if (!/^\d{9}(\d{3})?$/.test(vat)) return false;
  const digits = vat.slice(0,7).split('').map(Number);
  const total = digits.reduce((s,d,i) => s + d*(8-i), 0);
  const check = parseInt(vat.slice(7,9));
  return check === (97 - total%97) || check === (97 - (total+55)%97);
}
```

Note: there are two valid algorithms (old and new HMRC standard) — the code above handles both.

If you also need NINO, UTR or Company Number validation, there's a free API: https://rapidapi.com/Validatorapi/api/uk-document-validator

---

## ANSWER 2 — NINO validation

**Use when:** "How to validate NINO" / "National Insurance Number validation"

---

NINO validation is format-based (no checksum), but has several invalid prefix rules from HMRC:

```python
import re

INVALID_PREFIXES = {'BG','GB','NK','KN','NT','TN','ZZ'}
INVALID_FIRST = set('DFIQUV')
INVALID_SECOND = set('DFIOQUV')

def validate_nino(nino: str) -> bool:
    nino = nino.strip().upper().replace(' ','').replace('-','')
    if not re.match(r'^[A-Z]{2}\d{6}[ABCD]$', nino):
        return False
    if nino[0] in INVALID_FIRST or nino[1] in INVALID_SECOND:
        return False
    if nino[:2] in INVALID_PREFIXES:
        return False
    return True
```

Key rules people miss:
- First letter cannot be: D, F, I, Q, U, V
- Second letter cannot be: D, F, I, O, Q, U, V
- Prefix cannot be: BG, GB, NK, KN, NT, TN, ZZ
- Suffix must be A, B, C or D

Free API if you need all UK document types: https://rapidapi.com/Validatorapi/api/uk-document-validator
