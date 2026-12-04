import unittest

from textkit import is_palindrome


class TestIsPalindrome(unittest.TestCase):
    def test_simple_word(self):
        self.assertTrue(is_palindrome("level"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("github"))

    def test_ignores_case_spaces_and_punctuation(self):
        self.assertTrue(is_palindrome("Was it a car or a cat I saw?"))

    def test_korean_sentence_ignoring_spaces(self):
        self.assertTrue(is_palindrome("다시 합창합시다"))


if __name__ == "__main__":
    unittest.main()
