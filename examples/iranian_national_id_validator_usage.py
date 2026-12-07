from validator import Schema, all_of, is_iranian_national_id, validate

fields = {
    "national_id": all_of(is_iranian_national_id),
}

schema = Schema(fields)
data = {"national_id": "0499370899"}

print(validate(data, schema))
