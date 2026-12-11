import unittest

from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter


class TestInlineMarkdown(unittest.TestCase):

    def test_split_bold(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_split_italic(self):
        node = TextNode("This is _italic_ text", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_split_code(self):
        node = TextNode("This is `code` text", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_multiple_delimiters(self):
        node = TextNode("**Hello** and **world**", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("Hello", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ]
        )

    def test_no_delimiter(self):
        node = TextNode("Normal text", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(new_nodes, [node])

    def test_only_formatted_text(self):
        node = TextNode("**Hello**", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(
            new_nodes,
            [TextNode("Hello", TextType.BOLD)]
        )

    def test_existing_formatted_node(self):
        node = TextNode("Already **bold**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(new_nodes, [node])

    def test_multiple_nodes(self):
        nodes = [
            TextNode("**Hello**", TextType.TEXT),
            TextNode("Existing italic", TextType.ITALIC),
            TextNode("**World**", TextType.TEXT),
        ]

        new_nodes = split_nodes_delimiter(
            nodes, "**", TextType.BOLD
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("Hello", TextType.BOLD),
                TextNode("Existing italic", TextType.ITALIC),
                TextNode("World", TextType.BOLD),
            ]
        )

    def test_successive_delimiters(self):
        node = TextNode(
            "This is **bold** and `code`",
            TextType.TEXT
        )

        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        new_nodes = split_nodes_delimiter(
            new_nodes, "`", TextType.CODE
        )

        self.assertEqual(
            new_nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("code", TextType.CODE),
            ]
        )

    def test_missing_closing_delimiter(self):
        node = TextNode("This is **bold", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_empty_list(self):
        new_nodes = split_nodes_delimiter(
            [], "**", TextType.BOLD
        )

        self.assertEqual(new_nodes, [])

    def test_empty_text(self):
        node = TextNode("", TextType.TEXT)
        new_nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(new_nodes, [])


if __name__ == "__main__":
    unittest.main()