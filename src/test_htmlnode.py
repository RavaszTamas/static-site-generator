import unittest

from htmlnode import HtmlNode


class TextHtmlNode(unittest.TestCase):
    def test_eq(self):
        node = HtmlNode("a", "Link", None, {"href":"#", "target":"_blank"})
        self.assertEqual(node.props_to_html(), " href=\"#\" target=\"_blank\" ")

    def test_eq_empty(self):
        node = HtmlNode("a", "Link", None, {})
        self.assertEqual(node.props_to_html(), "")

    def test_eq_none(self):
        node = HtmlNode("a", "Link", None, None)
        self.assertEqual(node.props_to_html(), "")

if __name__ == "__main__":
    unittest.main()