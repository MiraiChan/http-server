import re
from enum import Enum
from htmlnode import HTMLNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    result = []

    for block in blocks:
        block = block.strip()

        if block:
            result.append(block)

    return result

def block_to_block_type(block: str) -> BlockType:
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    lines = block.split("\n")

    if len(lines) >= 2 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if all(
        line.startswith(f"{index}. ")
        for index, line in enumerate(lines, start=1)
    ):
        return BlockType.ORDERED_LIST
        
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:

    blocks = markdown_to_blocks(markdown)

    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    children = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children

def paragraph_to_html_node(block: str) -> HTMLNode:
    text = block.replace("\n", " ")
    children = text_to_children(text)

    return ParentNode("p", children)

def heading_to_html_node(block: str) -> HTMLNode:
    level = len(block) - len(block.lstrip("#"))
    text = block[level + 1:]
    children = text_to_children(text)

    return ParentNode(f"h{level}", children)

def quote_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    new_lines = []

    for line in lines:
        new_lines.append(line[1:].strip())

    text = " ".join(new_lines)
    children = text_to_children(text)

    return ParentNode("blockquote", children)

def unordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    items = []

    for line in lines:
        text = line[2:]
        children = text_to_children(text)
        items.append(ParentNode("li", children))

    return ParentNode("ul", items)

def ordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    items = []

    for line in lines:
        text = line.split(". ", 1)[1]
        children = text_to_children(text)
        items.append(ParentNode("li", children))

    return ParentNode("ol", items)

def code_to_html_node(block: str) -> HTMLNode:
    text = block[4:-3]
    text_node = TextNode(text, TextType.CODE)
    html_node = text_node_to_html_node(text_node)

    return ParentNode("pre", [html_node])

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            node = paragraph_to_html_node(block)

        elif block_type == BlockType.HEADING:
            node = heading_to_html_node(block)

        elif block_type == BlockType.QUOTE:
            node = quote_to_html_node(block)

        elif block_type == BlockType.UNORDERED_LIST:
            node = unordered_list_to_html_node(block)

        elif block_type == BlockType.ORDERED_LIST:
            node = ordered_list_to_html_node(block)

        elif block_type == BlockType.CODE:
            node = code_to_html_node(block)

        else:
            raise ValueError("Invalid block type")

        children.append(node)

    return ParentNode("div", children)

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")

    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()

    raise ValueError("No h1 heading found")

