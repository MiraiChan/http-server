import unittest

from block_markdown import (
    markdown_to_blocks,
    block_to_block_type,
    BlockType,
)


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

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("# Hello"),
            BlockType.HEADING
        )

    def test_heading_six_levels(self):
        self.assertEqual(
            block_to_block_type("###### Hello"),
            BlockType.HEADING
        )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Hello"),
            BlockType.PARAGRAPH
        )

    def test_heading_without_space(self):
        self.assertEqual(
            block_to_block_type("#Hello"),
            BlockType.PARAGRAPH
        )

    def test_code_block(self):
        self.assertEqual(
            block_to_block_type("```\nprint('Hello')\n```"),
            BlockType.CODE
        )

    def test_unclosed_code_block(self):
        self.assertEqual(
            block_to_block_type("```\nprint('Hello')"),
            BlockType.PARAGRAPH
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type("> Hello\n> World"),
            BlockType.QUOTE
        )

    def test_quote_without_space(self):
        self.assertEqual(
            block_to_block_type(">Hello\n>World"),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        self.assertEqual(
            block_to_block_type("> Hello\nWorld"),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- Apple\n- Banana\n- Orange"),
            BlockType.UNORDERED_LIST
        )

    def test_unordered_list_without_space(self):
        self.assertEqual(
            block_to_block_type("-Apple\n-Banana"),
            BlockType.PARAGRAPH
        )

    def test_invalid_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- Apple\nBanana"),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. Apple\n2. Banana\n3. Orange"),
            BlockType.ORDERED_LIST
        )

    def test_ordered_list_wrong_start(self):
        self.assertEqual(
            block_to_block_type("2. Apple\n3. Banana"),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_wrong_sequence(self):
        self.assertEqual(
            block_to_block_type("1. Apple\n3. Banana"),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_without_space(self):
        self.assertEqual(
            block_to_block_type("1.Apple\n2.Banana"),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_repeated_number(self):
        self.assertEqual(
            block_to_block_type("1. Apple\n1. Banana"),
            BlockType.PARAGRAPH
        )

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("This is a normal paragraph"),
            BlockType.PARAGRAPH
        )

    def test_multiline_paragraph(self):
        self.assertEqual(
            block_to_block_type("First line\nSecond line"),
            BlockType.PARAGRAPH
        )


if __name__ == "__main__":
    unittest.main()