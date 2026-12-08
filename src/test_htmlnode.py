import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html(self):
        node = HTMLNode(
            tag="a",
            value="Google",
            props={
                "href": "https://www.google.com",
                "target": "_blank"
            }
        )

        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"'
        )

    def test_props_none(self):
        node = HTMLNode(tag="p", value="Hello")

        self.assertEqual(node.props_to_html(), "")

    def test_props_empty(self):
        node = HTMLNode(tag="p", props={})

        self.assertEqual(node.props_to_html(), "")


if __name__ == "__main__":
    unittest.main()
