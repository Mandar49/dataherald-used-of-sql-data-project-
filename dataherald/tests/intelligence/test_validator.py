# dataherald/tests/intelligence/test_validator.py
import unittest
from dataherald.intelligence.validation.validator import Validator

class TestValidator(unittest.TestCase):
    def setUp(self):
        self.validator = Validator()

    def test_validate_with_data(self):
        sql_result = ([{"product": "A", "sales": 100}], {"columns": ["product", "sales"]})
        self.assertTrue(self.validator.validate(sql_result))

    def test_validate_with_empty_list(self):
        sql_result = ([], {"columns": ["product", "sales"]})
        self.assertFalse(self.validator.validate(sql_result))

    def test_validate_with_none(self):
        sql_result = None
        self.assertFalse(self.validator.validate(sql_result))

    def test_validate_with_error_string(self):
        sql_result = ("Error: Invalid syntax", None)
        self.assertFalse(self.validator.validate(sql_result))

if __name__ == '__main__':
    unittest.main()
