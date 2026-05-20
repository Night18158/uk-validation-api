VAT_ENTITY_TYPES = {
    "GD": "UK Government Department",
    "HA": "UK Health Authority",
}


def validate_vat(value: str) -> dict:
    vat = value.strip().upper().replace(" ", "").replace("-", "")

    if vat.startswith("GB"):
        vat = vat[2:]

    if vat[:2] in VAT_ENTITY_TYPES:
        entity = VAT_ENTITY_TYPES[vat[:2]]
        digits = vat[2:]
        if len(digits) == 3 and digits.isdigit():
            return {"input": value, "valid": True, "type": "VAT", "subtype": entity, "country": "GB"}
        return {"input": value, "valid": False, "type": "VAT", "error": f"{entity} VAT must be 3 digits after prefix"}

    # Standard: 9 or 12 digits
    if not vat.isdigit():
        return {"input": value, "valid": False, "error": "VAT number must be digits (optionally prefixed with GB)"}

    if len(vat) not in (9, 12):
        return {"input": value, "valid": False, "error": f"UK VAT must be 9 or 12 digits (got {len(vat)})"}

    digits = [int(d) for d in vat[:7]]
    weights = [8, 7, 6, 5, 4, 3, 2]
    total = sum(d * w for d, w in zip(digits, weights))
    check_digits = int(vat[7:9])

    # Old algorithm
    remainder = total % 97
    check_old = 97 - remainder
    # New algorithm (for numbers where old gives >= 100)
    check_new = 97 - ((total + 55) % 97)

    valid = check_digits in (check_old, check_new)

    return {
        "input": value,
        "valid": valid,
        "type": "VAT",
        "country": "GB",
        "formatted": f"GB{vat[:3]} {vat[3:6]} {vat[6:9]}" + (f" {vat[9:]}" if len(vat) == 12 else ""),
    }
