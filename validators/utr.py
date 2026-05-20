def validate_utr(value: str) -> dict:
    utr = value.strip().replace(" ", "").replace("-", "")

    if not utr.isdigit():
        return {"input": value, "valid": False, "error": "UTR must contain only digits"}

    if len(utr) != 10:
        return {"input": value, "valid": False, "error": f"UTR must be exactly 10 digits (got {len(utr)})"}

    # HMRC checksum: weights 2,1,9,8,7,6,5,4,3,2 applied to all 10 digits
    # Sum mod 11; if remainder is 0 or 1, check digit (first digit) rules apply
    weights = [2, 1, 9, 8, 7, 6, 5, 4, 3, 2]
    total = sum(int(d) * w for d, w in zip(utr, weights))
    remainder = total % 11

    check_map = {0: 2, 1: 1, 2: 9, 3: 8, 4: 7, 5: 6, 6: 5, 7: 4, 8: 3, 9: 2, 10: 1}
    expected_check = check_map.get(remainder)
    actual_check = int(utr[0])

    valid = expected_check == actual_check

    return {
        "input": value,
        "valid": valid,
        "type": "UTR",
        "formatted": f"{utr[:5]} {utr[5:]}",
    }
