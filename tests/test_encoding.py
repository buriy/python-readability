import unittest

from readability import Document
from readability.encoding import get_encoding


class TestGetEncoding(unittest.TestCase):
    def test_unknown_declared_charset_falls_back(self):
        page = (
            b"<html><head><meta charset='x-unknown-xyz'>"
            b"<title>Example title</title></head>"
            b"<body><p>Hello world, this is a test page.</p></body></html>"
        )
        encoding = get_encoding(page)
        # The declared charset is not a real codec, so detection must
        # fall back instead of raising LookupError.
        self.assertNotEqual(encoding, "x-unknown-xyz")
        page.decode(encoding)

    def test_document_with_unknown_declared_charset(self):
        page = (
            b"<html><head><meta charset='x-unknown-xyz'>"
            b"<title>Example title</title></head>"
            b"<body><article><p>"
            + b"Security article with useful explanatory text. " * 8
            + b"</p></article></body></html>"
        )
        self.assertEqual(Document(page).title(), "Example title")


if __name__ == "__main__":
    unittest.main()
