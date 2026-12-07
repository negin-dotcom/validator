def validate_iranian_phone_number(phone_number: str) -> bool:
    """Check whether the Iranian phone number has a valid format."""
    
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
