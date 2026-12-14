import unittest

from textnode import TextNode, TextType
from inline_markdown import (
    split_nodes_delimiter,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)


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

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is an ![image](https://example.com/image.png)"
        )

        self.assertListEqual(
            [("image", "https://example.com/image.png")],
            matches
        )

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "![cat](cat.png) and ![dog](dog.png)"
        )

        self.assertEqual(
            matches,
            [("cat", "cat.png"), ("dog", "dog.png")]
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "Visit [Google](https://google.com)"
        )

        self.assertEqual(
            matches,
            [("Google", "https://google.com")]
        )

    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "[Google](https://google.com) and [Apple](https://apple.com)"
        )

        self.assertEqual(
            matches,
            [
                ("Google", "https://google.com"),
                ("Apple", "https://apple.com"),
            ]
        )

    def test_links_ignore_images(self):
        matches = extract_markdown_links(
            "![cat](cat.png) and [Google](https://google.com)"
        )

        self.assertEqual(
            matches,
            [("Google", "https://google.com")]
        )

    def test_images_ignore_links(self):
        matches = extract_markdown_images(
            "[Google](https://google.com) and ![cat](cat.png)"
        )

        self.assertEqual(matches, [("cat", "cat.png")])

    def test_no_images(self):
        self.assertEqual(
            extract_markdown_images("Normal text"),
            []
        )

    def test_no_links(self):
        self.assertEqual(
            extract_markdown_links("Normal text"),
            []
        )

    def test_split_images(self):
        node = TextNode(
            "This is ![cat](cat.png) and ![dog](dog.png)",
            TextType.TEXT
        )

        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ],
            split_nodes_image([node])
        )

    def test_split_single_image(self):
        node = TextNode("![cat](cat.png)", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [TextNode("cat", TextType.IMAGE, "cat.png")]
        )

    def test_split_image_with_trailing_text(self):
        node = TextNode(
            "![cat](cat.png) is cute",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" is cute", TextType.TEXT),
            ]
        )

    def test_split_no_images(self):
        node = TextNode("Normal text", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [node]
        )

    def test_split_images_ignore_formatted_nodes(self):
        node = TextNode("![cat](cat.png)", TextType.BOLD)

        self.assertEqual(
            split_nodes_image([node]),
            [node]
        )

    def test_split_adjacent_images(self):
        node = TextNode(
            "![cat](cat.png)![dog](dog.png)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ]
        )

    def test_split_images_empty_list(self):
        self.assertEqual(split_nodes_image([]), [])

    def test_split_links(self):
        node = TextNode(
            "Visit [Google](https://google.com) and "
            "[Apple](https://apple.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com"
                ),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "Apple",
                    TextType.LINK,
                    "https://apple.com"
                ),
            ]
        )

    def test_split_single_link(self):
        node = TextNode(
            "[Google](https://google.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com"
                )
            ]
        )

    def test_split_link_with_trailing_text(self):
        node = TextNode(
            "[Google](https://google.com) is useful",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com"
                ),
                TextNode(" is useful", TextType.TEXT),
            ]
        )

    def test_split_no_links(self):
        node = TextNode("Normal text", TextType.TEXT)

        self.assertEqual(
            split_nodes_link([node]),
            [node]
        )

    def test_split_links_ignore_formatted_nodes(self):
        node = TextNode(
            "[Google](https://google.com)",
            TextType.CODE
        )

        self.assertEqual(
            split_nodes_link([node]),
            [node]
        )

    def test_split_adjacent_links(self):
        node = TextNode(
            "[First](first.com)[Second](second.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("First", TextType.LINK, "first.com"),
                TextNode("Second", TextType.LINK, "second.com"),
            ]
        )

    def test_split_links_ignore_images(self):
        node = TextNode(
            "![cat](cat.png) and [cat](cat.png)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("![cat](cat.png) and ", TextType.TEXT),
                TextNode("cat", TextType.LINK, "cat.png"),
            ]
        )

    def test_split_images_and_links(self):
        node = TextNode(
            "![cat](cat.png) and [Google](google.com)",
            TextType.TEXT
        )

        new_nodes = split_nodes_image([node])
        new_nodes = split_nodes_link(new_nodes)

        self.assertEqual(
            new_nodes,
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ]
        )

    def test_split_links_empty_list(self):
        self.assertEqual(split_nodes_link([]), [])

    def test_text_to_textnodes_plain(self):
        self.assertEqual(
            text_to_textnodes("Hello world"),
            [TextNode("Hello world", TextType.TEXT)]
        )

    def test_text_to_textnodes_bold(self):
        self.assertEqual(
            text_to_textnodes("Hello **world**"),
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
            ]
        )

    def test_text_to_textnodes_italic(self):
        self.assertEqual(
            text_to_textnodes("Hello _world_"),
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.ITALIC),
            ]
        )

    def test_text_to_textnodes_code(self):
        self.assertEqual(
            text_to_textnodes("Run `print()`"),
            [
                TextNode("Run ", TextType.TEXT),
                TextNode("print()", TextType.CODE),
            ]
        )

    def test_text_to_textnodes_image(self):
        self.assertEqual(
            text_to_textnodes("![cat](cat.png)"),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ]
        )

    def test_text_to_textnodes_link(self):
        self.assertEqual(
            text_to_textnodes("[Google](https://google.com)"),
            [
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com"
                ),
            ]
        )

    def test_text_to_textnodes_all_types(self):
        text = (
            "This is **text** with an _italic_ word "
            "and a `code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg"
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode(
                    "link",
                    TextType.LINK,
                    "https://boot.dev"
                ),
            ]
        )

    def test_text_to_textnodes_empty(self):
        self.assertEqual(text_to_textnodes(""), [])

if __name__ == "__main__":
    unittest.main()