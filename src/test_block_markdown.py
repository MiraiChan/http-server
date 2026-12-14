import unittest

from block_markdown import markdown_to_blocks


class TestBlockMarkdown(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ]
        )

    def test_single_block(self):
        self.assertEqual(
            markdown_to_blocks("Hello world"),
            ["Hello world"]
        )

    def test_multiple_blocks(self):
        self.assertEqual(
            markdown_to_blocks("# Heading\n\nParagraph\n\n- Item"),
            ["# Heading", "Paragraph", "- Item"]
        )

    def test_excessive_newlines(self):
        self.assertEqual(
            markdown_to_blocks("First\n\n\n\nSecond"),
            ["First", "Second"]
        )

    def test_whitespace(self):
        self.assertEqual(
            markdown_to_blocks("  First  \n\n  Second  "),
            ["First", "Second"]
        )

    def test_single_newline(self):
        self.assertEqual(
            markdown_to_blocks("First line\nSecond line"),
            ["First line\nSecond line"]
        )

    def test_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_only_whitespace(self):
        self.assertEqual(markdown_to_blocks("  \n\n  "), [])


if __name__ == "__main__":
    unittest.main()