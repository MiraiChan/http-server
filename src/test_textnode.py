import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):

    def test_eq(self):
        # Create two nodes with identical properties
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)

        # The nodes should be equal
        self.assertEqual(node, node2)

    def test_different_text_type(self):
        # Same text but different text types
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)

        # The nodes should not be equal
        self.assertNotEqual(node, node2)

    def test_different_url(self):
        # The first node has a default URL of None
        node = TextNode("Hello", TextType.LINK)

        # The second node has a URL
        node2 = TextNode("Hello", TextType.LINK, "https://example.com")

        # The nodes should not be equal
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
