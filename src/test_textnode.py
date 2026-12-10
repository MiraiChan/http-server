import unittest
from textnode import TextNode, TextType, text_node_to_html_node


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

class TestTextNodeToHTMLNode(unittest.TestCase):

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_code(self):
        node = TextNode("print()", TextType.CODE)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print()")

    def test_link(self):
        node = TextNode(
            "Google",
            TextType.LINK,
            "https://google.com"
        )
        html_node = text_node_to_html_node(node)

        # Проверяем тег и текст ссылки
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Google")

        # Проверяем атрибут href
        self.assertEqual(
            html_node.props,
            {"href": "https://google.com"}
        )

    def test_image(self):
        node = TextNode(
            "My image",
            TextType.IMAGE,
            "image.png"
        )
        html_node = text_node_to_html_node(node)

        # Проверяем тег и пустое значение
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")

        # Проверяем атрибуты изображения
        self.assertEqual(
            html_node.props,
            {"src": "image.png", "alt": "My image"}
        )

    def test_invalid_type(self):
        node = TextNode("Hello", "invalid")

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

if __name__ == "__main__":
    unittest.main()
