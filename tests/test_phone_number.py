import unittest

from validator.phone_number import validate_iranian_phone_number


class TestPhoneNumberValidator(unittest.TestCase):
    def test_iranian_phone_numbers_that_are_accepted(self):
        for phone_number in ["+989124051217", "+98 912 405 1217", "0912 405 1217",
                             "09124051217", "912 405 1217", "9124051217",
                             "0912-405-1217", "(+98) 912-405-1217"]:
            with self.subTest(phone_number=phone_number):
                self.assertTrue(validate_iranian_phone_number(phone_number))

    def test_iranian_phone_numbers_that_are_rejected(self):
        for phone_number in ["+98 abc 1217", "0898-42-45-18",
                             "12345678914", "1.289562211"]:
            with self.subTest(phone_number=phone_number):
                self.assertFalse(validate_iranian_phone_number(phone_number))


if __name__ == "__main__":
    unittest.main()
