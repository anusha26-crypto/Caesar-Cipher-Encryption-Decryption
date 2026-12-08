import unittest
from caesar_cipher import encrypt, decrypt


class CaesarCipherTests(unittest.TestCase):
    def test_basic_encryption(self):
        self.assertEqual(encrypt("HELLO", 3), "KHOOR")

    def test_basic_decryption(self):
        self.assertEqual(decrypt("KHOOR", 3), "HELLO")

    def test_mixed_case_and_spaces(self):
        self.assertEqual(encrypt("Hello World", 3), "Khoor Zruog")

    def test_punctuation_and_numbers(self):
        self.assertEqual(encrypt("Meet me at 5!", 2), "Oggv og cv 5!")

    def test_shift_larger_than_alphabet(self):
        self.assertEqual(encrypt("ABC", 29), "DEF")

    def test_negative_shift(self):
        self.assertEqual(encrypt("DEF", -3), "ABC")

    def test_round_trip(self):
        message = "Cyber Security 101!"
        self.assertEqual(decrypt(encrypt(message, 11), 11), message)

    def test_empty_message(self):
        self.assertEqual(encrypt("", 4), "")


if __name__ == "__main__":
    unittest.main()
