import re

COMPANY_PREFIXES = {
    "SC": "Scottish company",
    "NI": "Northern Ireland company",
    "OC": "Limited Liability Partnership",
    "SO": "Scottish Limited Liability Partnership",
    "NC": "Northern Ireland Limited Liability Partnership",
    "R":  "Royal Charter company",
    "IP": "Industrial and Provident company",
    "SP": "Scottish Industrial and Provident company",
    "IC": "Industrial and Provident company (NI)",
    "SI": "Scottish charity",
    "NF": "Northern Ireland charity",
    "CE": "Charitable Incorporated Organisation",
    "CS": "Scottish Charitable Incorporated Organisation",
    "GE": "European Economic Interest Grouping",
    "ZC": "Unregistered company",
    "FC": "Overseas company",
    "BR": "Branch of overseas company",
    "AC": "Assurance company",
    "NA": "Northern Ireland assurance company",
    "SA": "Scottish assurance company",
}


def validate_company(value: str) -> dict:
    number = value.strip().upper().replace(" ", "").replace("-", "")

    # Check for lettered prefix
    for prefix in sorted(COMPANY_PREFIXES.keys(), key=len, reverse=True):
        if number.startswith(prefix):
            digits = number[len(prefix):]
            expected_len = 6
            if not digits.isdigit() or len(digits) != expected_len:
                return {
                    "input": value,
                    "valid": False,
                    "error": f"{prefix} company number must be {expected_len} digits after the prefix",
                }
            return {
                "input": value,
                "valid": True,
                "type": "COMPANY_NUMBER",
                "company_type": COMPANY_PREFIXES[prefix],
                "formatted": f"{prefix}{digits.zfill(6)}",
            }

    # Standard: 8 digits (zero-padded)
    if not number.isdigit():
        return {"input": value, "valid": False, "error": "Company number must be digits or a valid prefix + digits"}

    if len(number) > 8:
        return {"input": value, "valid": False, "error": f"Company number too long (max 8 digits, got {len(number)})"}

    padded = number.zfill(8)
    return {
        "input": value,
        "valid": True,
        "type": "COMPANY_NUMBER",
        "company_type": "Private limited company (Ltd) or Public limited company (PLC)",
        "formatted": padded,
    }
