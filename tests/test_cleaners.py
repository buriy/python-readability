import unittest

from readability.cleaners import clean_attributes


class CleanAttributesTestCase(unittest.TestCase):
    def test_strips_event_handler_attributes(self):
        self.assertEqual(
            clean_attributes('<p onclick="x()">hi</p>'),
            "<p>hi</p>",
        )
        self.assertEqual(
            clean_attributes("<a href=\"/x\" onmouseover='y()'>hi</a>"),
            '<a href="/x">hi</a>',
        )

    def test_strips_style_attribute(self):
        self.assertEqual(
            clean_attributes('<p style="color:red">hi</p>'),
            "<p>hi</p>",
        )

    def test_keeps_unrelated_attributes(self):
        self.assertEqual(
            clean_attributes('<p o="1" data-onclick="x">hi</p>'),
            '<p o="1" data-onclick="x">hi</p>',
        )


if __name__ == "__main__":
    unittest.main()
