from typing import List

from htmlnode import HtmlNode, LeafNode, ParentNode
from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks
from markdown_extractor import text_to_text_nodes
from textnode import text_node_to_html_node


def block_type_to_html_node(block_type: BlockType) -> HtmlNode:

    if block_type == BlockType.CODE:
        return ParentNode("code", [])
    elif block_type == BlockType.HEADING:
        return ParentNode("h1")
    elif block_type == BlockType.ORDERED_LIST:
        return ParentNode("ol")
    elif block_type == BlockType.UNORDERED_LIST:
        return ParentNode("ul")
    elif block_type == BlockType.QUOTE:
        return ParentNode("q")
    else:
        return ParentNode("p")


def sanitize_block_text(text: str, block_type: BlockType):
    if block_type == BlockType.CODE:
        return ParentNode("code", [])
    elif block_type == BlockType.HEADING:
        return ParentNode("h1")
    elif block_type == BlockType.ORDERED_LIST:
        return ParentNode("ol")
    elif block_type == BlockType.UNORDERED_LIST:
        return ParentNode("ul")
    elif block_type == BlockType.QUOTE:
        return ParentNode("q")
    else:
        return ParentNode("p")


def text_to_children(text: str, block_type: BlockType) -> List[HtmlNode]:
    if block_type == BlockType.CODE:
        return [LeafNode(tag="code", value=text.strip("```").lstrip("\n"))]
    elif block_type == BlockType.HEADING:
        text = text.lstrip().lstrip("#").lstrip()
    elif block_type == BlockType.ORDERED_LIST:
        raw_rows = text.strip().split("\n")
        html_nodes = []
        for idx, row in enumerate(raw_rows):
            row = row.lstrip(f"{idx+1}. ")
            children = [text_node_to_html_node(n) for n in text_to_text_nodes(row)]
            html_nodes.append(ParentNode("li", children=children))
        return html_nodes
    elif block_type == BlockType.UNORDERED_LIST:
        text_nodes = [
            text_to_text_nodes(x.lstrip("- ")) for x in text.strip().split("\n")
        ]
        html_nodes = []
        for row in text_nodes:
            children = []
            for node in row:
                children.append(text_node_to_html_node(node))
            html_nodes.append(ParentNode("li", children=children))
        return html_nodes

    elif block_type == BlockType.QUOTE:
        text = "\n".join([x.lstrip("> ") for x in text.strip().split("\n")])

    nodes = [text_node_to_html_node(n) for n in text_to_text_nodes(text)]
    return nodes


def header_type(text: str) -> str:
    if text.startswith("######"):
        return "h6"
    elif text.startswith("#####"):
        return "h5"
    elif text.startswith("####"):
        return "h4"
    elif text.startswith("###"):
        return "h3"
    elif text.startswith("##"):
        return "h2"
    elif text.startswith("#"):
        return "h1"
    raise ValueError("invalid header type: " + text)


def markdown_to_html_node(text: str) -> HtmlNode:
    blocks = markdown_to_blocks(text)
    nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        children = text_to_children(block, block_type)
        if block_type == BlockType.CODE:
            nodes.append(ParentNode("pre", children))
        elif block_type == BlockType.HEADING:
            header_tag = header_type(block.strip())
            nodes.append(ParentNode(header_tag, children))
        elif block_type == BlockType.ORDERED_LIST:
            nodes.append(ParentNode("ol", children))
        elif block_type == BlockType.UNORDERED_LIST:
            nodes.append(ParentNode("ul", children))
        elif block_type == BlockType.QUOTE:
            nodes.append(ParentNode("blockquote", children))
        else:
            nodes.append(ParentNode("p", children))
    return ParentNode("div", nodes)
