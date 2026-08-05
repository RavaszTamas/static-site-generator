from enum import Enum
from functools import reduce
import re
from typing import List, Tuple

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:

    def __init__(self, text: str, text_type, url: str = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, value):
        if not isinstance(value, TextNode):
            return False
        return (
            self.text == value.text
            and self.text_type == value.text_type
            and self.url == value.url
        )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    elif text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    elif text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    elif text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    elif text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    elif text_node.text_type == TextType.IMAGE:
        return LeafNode("img", None, {"src": text_node.url, "alt": text_node.text})
    else:
        raise ValueError("Invalid text node type")


def split_nodes_delimiter(
    old_nodes: List[TextNode], delimiter: str, text_type: TextType
) -> List[TextNode]:

    new_nodes = []

    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue 
        
        sub_node_values = node.text.split(delimiter)

        if len(sub_node_values) % 2 == 0:
            raise ValueError(
                f"Invalid markdown syntax! value={node.txt}, delimiter={delimiter}"
            )
            

        for i in range(len(sub_node_values)):
            if sub_node_values[i] == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(sub_node_values[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(sub_node_values[i], text_type))
                
    return new_nodes

def split_nodes_image(old_nodes: List[TextNode]) -> List[TextNode]:
    new_nodes = []
    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue 
        
        text = node.text
        images = extract_markdown_images(text)
        
        if len(images) == 0:
            new_nodes.append(node)
            continue

        for image in images:
            # splitting of the sections by using the image itself as a delimiter
            sections = text.split(f"![{image[0]}]({image[1]})", maxsplit=1)
            
            if len(sections) != 2:
                raise ValueError("Invalid markdown, image section not closed!")
            

            if sections[0].strip() != "":
                new_nodes.append(TextNode(text=sections[0], text_type=TextType.TEXT))
                
            new_nodes.append(TextNode(text=image[0], text_type=TextType.IMAGE, url=image[1]))
            # using the rest of the sections to get all the images
            text = sections[1]
        
        # adding what is left
        if text.strip() != "":
            new_nodes.append(TextNode(text=text,text_type=TextType.TEXT))
            
    return new_nodes
    
def split_nodes_link(old_nodes: List[TextNode]) -> List[TextNode]:
    new_nodes = []
    for node in old_nodes:
        
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue 

        text = node.text
        links = extract_markdown_links(text)
        
        if len(links) == 0:
            new_nodes.append(node)
            continue
        
        for link in links:
            # splitting of the sections by using the image itself as a delimiter
            sections = text.split(f"[{link[0]}]({link[1]})", maxsplit=1)
            
            if len(sections) != 2:
                raise ValueError("Invalid markdown, link section not closed!")
            
            if sections[0].strip() != "":
                new_nodes.append(TextNode(text=sections[0], text_type=TextType.TEXT))
                
            new_nodes.append(TextNode(text=link[0], text_type=TextType.LINK, url=link[1]))
            # using the rest of the sections to get all the images
            text = sections[1]
        
        # adding what is left
        if text.strip() != "":
            new_nodes.append(TextNode(text=text,text_type=TextType.TEXT))
    
    return new_nodes

def text_to_text_nodes(text:str):
    steps = [
        split_nodes_link,
        split_nodes_image,
        lambda n: split_nodes_delimiter(n, "**", TextType.BOLD),
        lambda n: split_nodes_delimiter(n, "`", TextType.CODE),
        lambda n: split_nodes_delimiter(n, "_", TextType.ITALIC),
    ]
    
    return reduce(lambda nodes, step: step(nodes), steps, [TextNode(text=text, text_type=TextType.TEXT)])

def extract_markdown_images(text:str) -> List[Tuple[str, str]]:

    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)

def extract_markdown_links(text:str) -> List[Tuple[str, str]]:

    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)