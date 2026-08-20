
from typing import List

from htmlnode import HtmlNode, ParentNode
from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks

def block_type_to_html_node(block_type:BlockType) -> HtmlNode:
    
    if block_type == BlockType.CODE:
        return ParentNode("code",[])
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

def sanitize_block_text(text:str, block_type:BlockType):
    if block_type == BlockType.CODE:
        return ParentNode("code",[])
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


def text_to_children(text:str, block_type:BlockType) -> List[HtmlNode]:
    ...
    

def markdown_to_html_node(text:str) -> HtmlNode:
    blocks =  markdown_to_blocks(text)
    root = ParentNode("div",[])
    for block in blocks:
        block_type = block_to_block_type(block)
        node = text_to_children(block, block_type)
        if block_type == BlockType.CODE:
            return ParentNode("code",[])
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

        
            