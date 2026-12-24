import unittest
from validation import email, password, phone

class TestValidation(unittest.TestCase):
    def test_email(self):
        self.assertTrue(email("user@example.com"))
        self.assertFalse(email("user@@example.com"))

    def test_password(self):
        self.assertTrue(password("abcdefg1"))
        self.assertFalse(password("abcdef1"))
        self.assertFalse(password("abcdefgh"))

    def test_phone(self):
        self.assertTrue(phone("+380501234567"))
        self.assertFalse(phone("+38050123456"))
