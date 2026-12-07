import unittest
from decimal import Decimal

from validator.national_id import is_iranian_national_id


class TestIranianNationalIDValidator(unittest.TestCase):
    def test_iranian_national_ids_that_are_accepted(self):
        for national_id in ["0499370899", "1234567891"]:
            with self.subTest(national_id=national_id):
                self.assertTrue(is_iranian_national_id(national_id))

    def test_iranian_national_ids_that_are_rejected(self):
        for national_id in ["0499370894", "1234567892"]:
            with self.subTest(national_id=national_id):
                self.assertFalse(is_iranian_national_id(national_id))
    
    def test_invalid_national_ids_raises(self):
        for national_id in [10, 10.2, float("nan"), Decimal("1.5"), 
                            True, False, 0, 1]:
            with (
                self.subTest(national_id=national_id),
                self.assertRaisesRegex(TypeError, "must be of type str")
            ):
                is_iranian_national_id(national_id)


if __name__ == "__main__":
    unittest.main()
