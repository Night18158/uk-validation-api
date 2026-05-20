import re

# Invalid first letter prefixes
INVALID_PREFIXES = {"BG", "GB", "NK", "KN", "NT", "TN", "ZZ"}
# Invalid first letters
INVALID_FIRST = set("DFIQUV")
# Invalid second letters
INVALID_SECOND = set("DFIOQUV")
# Valid suffix letters
VALID_SUFFIX = set("ABCD")


def validate_nino(value: str) -> dict:
    nino = value.strip().upper().replace(" ", "").replace("-", "")

    if len(nino) != 9:
        return {"input": value, "valid": False, "error": "NINO must be 9 characters (2 letters + 6 digits + 1 letter)"}

    prefix = nino[:2]
    middle = nino[2:8]
    suffix = nino[8]

    if not prefix.isalpha():
        return {"input": value, "valid": False, "error": "First 2 characters must be letters"}

    if not middle.isdigit():
        return {"input": value, "valid": False, "error": "Characters 3-8 must be digits"}

    if prefix[0] in INVALID_FIRST:
        return {"input": value, "valid": False, "error": f"First letter cannot be {prefix[0]}"}

    if prefix[1] in INVALID_SECOND:
        return {"input": value, "valid": False, "error": f"Second letter cannot be {prefix[1]}"}

    if prefix in INVALID_PREFIXES:
        return {"input": value, "valid": False, "error": f"Prefix {prefix} is not allowed"}

    if suffix not in VALID_SUFFIX:
        return {"input": value, "valid": False, "error": "Last letter must be A, B, C or D"}

    return {
        "input": value,
        "valid": True,
        "type": "NINO",
        "formatted": f"{prefix[:1]} {prefix[1:]} {middle[:2]} {middle[2:4]} {middle[4:]} {suffix}",
    }
