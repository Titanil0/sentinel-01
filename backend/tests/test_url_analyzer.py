import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from url_analyzer import inspect_url


class URLAnalyzerTests(unittest.TestCase):
    def test_normalizes_domain(self):
        result = inspect_url("example.com")
        self.assertEqual(result["hostname"], "example.com")
        self.assertTrue(result["normalized_url"].startswith("https://"))

    def test_flags_plain_http(self):
        result = inspect_url("http://example.com")
        self.assertIn("plain-http", {item["code"] for item in result["indicators"]})

    def test_rejects_embedded_credentials(self):
        with self.assertRaises(ValueError):
            inspect_url("https://user:pass@example.com")

    def test_rejects_unsupported_scheme(self):
        with self.assertRaises(ValueError):
            inspect_url("javascript:alert(1)")

    def test_flags_shortener(self):
        result = inspect_url("https://bit.ly/abc")
        self.assertIn("shortener", {item["code"] for item in result["indicators"]})

    def test_does_not_fetch_destination(self):
        result = inspect_url("https://example.com")
        self.assertIn("La destination n'est jamais ouverte ni téléchargée par ce service.", result["limitations"])


if __name__ == "__main__":
    unittest.main()
