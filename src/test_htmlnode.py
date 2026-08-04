import unittest

from htmlnode import HtmlNode, LeafNode, ParentNode


class TextHtmlNode(unittest.TestCase):
    def test_eq(self):
        node = HtmlNode("a", "Link", None, {"href": "#", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="#" target="_blank" ')

    def test_eq_empty(self):
        node = HtmlNode("a", "Link", None, {})
        self.assertEqual(node.props_to_html(), "")

    def test_eq_none(self):
        node = HtmlNode("a", "Link", None, None)
        self.assertEqual(node.props_to_html(), "")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_p_props(self):
        node = LeafNode("p", "Hello, world!", {"href": "#"})
        self.assertEqual(node.to_html(), '<p href="#" >Hello, world!</p>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_grandchildren_empty_throws(self):
        child_node = ParentNode("span", [])
        parent_node = ParentNode("div", [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html(),


if __name__ == "__main__":
    unittest.main()
