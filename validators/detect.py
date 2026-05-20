from validators.vat import validate_vat
from validators.nino import validate_nino
from validators.company import validate_company
from validators.utr import validate_utr


def detect_and_validate(value: str) -> dict:
    v = value.strip().upper().replace(" ", "").replace("-", "")

    # VAT: starts with GB or is 9/12 digits, or GD/HA prefix
    if v.startswith("GB") or v[:2] in ("GD", "HA"):
        result = validate_vat(value)
        result["detected_as"] = "VAT"
        return result

    # NINO: 2 letters + 6 digits + 1 letter = 9 chars
    if len(v) == 9 and v[:2].isalpha() and v[2:8].isdigit() and v[8].isalpha():
        result = validate_nino(value)
        result["detected_as"] = "NINO"
        return result

    # UTR: exactly 10 digits
    if len(v) == 10 and v.isdigit():
        result = validate_utr(value)
        result["detected_as"] = "UTR"
        return result

    # Company number: up to 8 digits or prefix + digits
    company_prefixes = {"SC", "NI", "OC", "SO", "NC", "FC", "BR", "IP", "SP", "CE", "CS"}
    if (v.isdigit() and len(v) <= 8) or (len(v) >= 3 and v[:2] in company_prefixes):
        result = validate_company(value)
        result["detected_as"] = "COMPANY_NUMBER"
        return result

    # 9-digit number could be VAT without GB prefix
    if len(v) == 9 and v.isdigit():
        result = validate_vat(value)
        result["detected_as"] = "VAT"
        return result

    return {
        "input": value,
        "valid": False,
        "detected_as": None,
        "error": "Could not identify document type. Expected VAT (GB + 9 digits), NINO (2 letters + 6 digits + letter), UTR (10 digits), or Company Number (up to 8 digits or prefix + digits).",
    }
