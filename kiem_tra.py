import random
import subprocess
import sys
import time
import unittest
from pathlib import Path

from tach_tu_khoa import (
    best_split,
    count_fast,
    count_slow,
    is_valid_keyword,
    make_keywords,
    normalize,
)


class TestTachTuKhoa(unittest.TestCase):
    def test_1_count_fast_matches_slow_on_random_strings(self):
        dictionary = {"a", "ab", "ba", "aba"}
        random.seed(301)
        for _ in range(100):
            text = "".join(random.choice("ab") for _ in range(random.randint(1, 12)))
            self.assertEqual(count_fast(text, dictionary), count_slow(text, dictionary))

    def test_2_impossible_string(self):
        dictionary = {"dien", "may"}
        self.assertEqual(count_fast("xyz", dictionary), 0)
        self.assertIsNone(best_split("xyz", dictionary))

    def test_3_long_string_finishes_quickly(self):
        text = "sacduphong" * 30
        dictionary = make_keywords()
        start = time.perf_counter()
        result = count_fast(text, dictionary)
        suggestion = best_split(text, dictionary)
        elapsed = time.perf_counter() - start
        self.assertEqual(result, 3 ** 30)
        self.assertIsNotNone(suggestion)
        self.assertLess(elapsed, 1.0)

    def test_4_lexicographical_tie_break(self):
        dictionary = {"ab", "a", "b", "ba", "aba", "bab"}
        self.assertEqual(best_split("abab", dictionary), ["a", "bab"])

    def test_5_normalize(self):
        self.assertEqual(normalize(" Sac Du Phong "), "sacduphong")

    def test_6_keyword_validation(self):
        self.assertTrue(is_valid_keyword("laptop"))
        self.assertFalse(is_valid_keyword("a"))
        self.assertFalse(is_valid_keyword("dien may"))
        self.assertFalse(is_valid_keyword("dien123"))
        self.assertFalse(is_valid_keyword("a" * 21))

    def test_7_menu_invalid_choice_and_exit(self):
        root = Path(__file__).resolve().parent
        result = subprocess.run(
            [sys.executable, str(root / "main.py")],
            input="9\n5\n", text=True, capture_output=True, timeout=5,
        )
        self.assertIn("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.", result.stdout)
        self.assertIn("Đã thoát chương trình.", result.stdout)

    def test_8_cli_split_add_dictionary_and_exit(self):
        root = Path(__file__).resolve().parent
        result = subprocess.run(
            [sys.executable, str(root / "main.py")],
            input="1\nsacduphong\n2\nmayanh\n3\n5\n",
            text=True, capture_output=True, timeout=5,
        )
        self.assertIn("Có 3 cách tách.", result.stdout)
        self.assertIn("Đã thêm từ khóa: mayanh", result.stdout)
        self.assertIn("Từ điển từ khóa:", result.stdout)
        self.assertIn("mayanh", result.stdout)
        self.assertIn("Đã thoát chương trình.", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
