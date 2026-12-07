from typing import Any

from validator._helpers import _require_type
from validator.decorators import rule


def _calculate_checksum(digits: str) -> int:
    total = sum(
        int(digit) * weight 
        for digit, weight in zip(digits[:-1], range(10, 1, -1), strict=True)
    )

    remainder = total % 11

    return remainder if remainder < 2 else 11 - remainder


@rule("national-id", "must be a valid Iranian national ID")
def is_iranian_national_id(national_id: Any) -> bool:
    """Iranian national id has 10 digits."""

    _require_type(national_id, str)

    if len(national_id) != 10 or not national_id.isascii() or not national_id.isdigit():
        return False 

    if len(set(national_id)) == 1:   # All values cannot be the same
        return False

    return _calculate_checksum(national_id) == int(national_id[-1])
