from typing import Any

from validator._helpers import _require_type
from validator.decorators import rule


@rule("phone-number", "must be a valid Iranian phone number")
def is_iranian_phone_number(phone_number: Any) -> bool:
    """Check whether the Iranian phone number has a valid format."""

    _require_type(phone_number, str)
    
    phone_number = phone_number.strip().replace("-", "")
    phone_number = phone_number.replace("(", "")
    phone_number = phone_number.replace(")", "")
    phone_number = phone_number.replace(" ", "")

    if phone_number.startswith("+98"):
        phone_number = "0" + phone_number[3:]

    elif phone_number.startswith("9"):
        phone_number = "0" + phone_number

    if not phone_number.startswith("09"):   # Prefix validation
        return False

    return bool(phone_number.isdigit() and len(phone_number) == 11)
