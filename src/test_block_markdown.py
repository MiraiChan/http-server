import unittest

from block_markdown import (
    markdown_to_blocks,
    block_to_block_type,
    BlockType,
    markdown_to_html_node,
    extract_title,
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
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>",
        )

    def test_ordered_list_html(self):
        md = "1. Apple\n2. Banana\n3. Orange"
        html = markdown_to_html_node(md).to_html()

        self.assertEqual(
            html,
            "<div><ol><li>Apple</li><li>Banana</li>"
            "<li>Orange</li></ol></div>"
        )

    def test_ordered_list_with_italic(self):
        md = "1. _Apple_\n2. Banana"
        html = markdown_to_html_node(md).to_html()

        self.assertEqual(
            html,
            "<div><ol><li><i>Apple</i></li>"
            "<li>Banana</li></ol></div>"
        )

    def test_full_markdown_document(self):
        md = """
# Hello world

This is **bold** and _italic_ text.

> This is a quote

- Apple
- Banana

1. First
2. Second

```
print("Hello")
```
"""
        html = markdown_to_html_node(md).to_html()

        self.assertEqual(
            html,
            "<div>"
            "<h1>Hello world</h1>"
            "<p>This is <b>bold</b> and <i>italic</i> text.</p>"
            "<blockquote>This is a quote</blockquote>"
            "<ul><li>Apple</li><li>Banana</li></ul>"
            "<ol><li>First</li><li>Second</li></ol>"
            '<pre><code>print("Hello")\n</code></pre>'
            "</div>"
        )

    def test_empty_document(self):
        html = markdown_to_html_node("").to_html()

        self.assertEqual(html, "<div></div>")

    def test_document_with_whitespace(self):
        html = markdown_to_html_node("  \n\n  ").to_html()

        self.assertEqual(html, "<div></div>")

    def test_extract_title(self):
        self.assertEqual(
            extract_title("# Hello"),
            "Hello"
        )

    def test_extract_title_with_whitespace(self):
        self.assertEqual(
            extract_title("#   Hello   "),
            "Hello"
        )

    def test_extract_title_multiline(self):
        md = "Some text\n\n# My title\n\nAnother paragraph"

        self.assertEqual(
            extract_title(md),
            "My title"
        )

    def test_extract_title_ignore_h2(self):
        md = "## Subtitle\n\n# Main title"

        self.assertEqual(
            extract_title(md),
            "Main title"
        )

    def test_extract_title_multiple_h1(self):
        md = "# First title\n\n# Second title"

        self.assertEqual(
            extract_title(md),
            "First title"
        )

    def test_extract_title_missing(self):
        with self.assertRaises(ValueError):
            extract_title("Normal paragraph")

    def test_extract_title_only_h2(self):
        with self.assertRaises(ValueError):
            extract_title("## Subtitle")

    def test_extract_title_empty(self):
        with self.assertRaises(ValueError):
            extract_title("")

if __name__ == "__main__":
    unittest.main()