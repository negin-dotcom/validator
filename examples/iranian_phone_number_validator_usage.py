from validator import Schema, all_of, is_iranian_phone_number, validate

fields = {
    "phone_number": all_of(is_iranian_phone_number),
}

schema = Schema(fields)
data = {"phone_number": "+98-912-405-1217"}

print(validate(data, schema))
