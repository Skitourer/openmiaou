"""Tests of the private data check, on fictitious data."""

import unittest

from check_private_data import find_private_data


class FindPrivateData(unittest.TestCase):
    def test_reports_each_kind(self) -> None:
        for text, kind in {
            "open('/home/someone/x')": "absolute local path",
            "C:\\Users\\someone": "absolute local path",
            "someone@example.org": "e-mail address",
            "http://192.168.1.20": "private network address",
            "https://claude.ai/artifact/abc": "private Claude page",
        }.items():
            self.assertEqual(find_private_data(text), [(1, kind)])

    def test_accepts_public_text(self) -> None:
        text = "1+x@users.noreply.github.com\n/usr/share/kicad\nversion 10.0.8\nclaude.com"
        self.assertEqual(find_private_data(text), [])


if __name__ == "__main__":
    unittest.main()
