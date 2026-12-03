"""Run: python3 -m unittest  (stdlib only, no Flask needed)."""
import unittest

from utils import MAX_LENGTH, utility

UPPER, LOWER, DIGITS, SYMBOLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz", "1234567890", "!@$#?&"


class CrackTime(unittest.TestCase):
    def test_long_password_does_not_overflow(self):
        self.assertEqual(utility().cracktime("aB3!" * 60, 50_000_000), "∞ millennia False")

    def test_short_password_matches_brute_force(self):
        self.assertEqual(utility().cracktime("aB3dE5gH", 50_000_000), "50 days True")

    def test_bad_hash_rates_are_rejected(self):
        for hps in (0, -5, "abc", None):
            with self.assertRaises(ValueError):
                utility().cracktime("abc", hps)

    def test_empty_password_is_rejected(self):
        for password in ("", "   ", None):
            with self.assertRaises(ValueError):
                utility().cracktime(password, 50_000_000)


class Generator(unittest.TestCase):
    def test_every_selected_set_appears(self):
        for _ in range(500):
            p = utility.GeneratePassword("4", True, True, True, True)
            self.assertEqual(len(p), 4)
            for chars in (UPPER, LOWER, DIGITS, SYMBOLS):
                self.assertTrue(any(c in chars for c in p), p)

    def test_invalid_requests_are_rejected(self):
        for args in (("8", False, False, False, False), ("0", True, False, False, False),
                     (str(MAX_LENGTH + 1), True, False, False, False), ("x", True, False, False, False),
                     ("2", True, True, True, False)):
            with self.assertRaises(ValueError):
                utility.GeneratePassword(*args)


if __name__ == "__main__":
    unittest.main()
