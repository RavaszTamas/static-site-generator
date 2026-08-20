from enum import Enum
import re
from typing import List

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(text: str) -> List[str]:
    return [x.strip() for x in text.split("\n\n") if x.strip() != ""]

    
def block_to_block_type(text:str) -> BlockType:
    
    if re.match(r"^#{1,6} .*$", text):
        return BlockType.HEADING
    elif re.match(r"```\n[\s\S]*```", text):
        return BlockType.CODE
    elif re.match(r"^(?:>.*\n)+", text):
        return BlockType.QUOTE
    elif re.match(r'^(?:- .*\n?)+$', text):
        return BlockType.UNORDERED_LIST
    elif text:
        for idx, line in enumerate(text.split("\n"), start=1):
            if not line.startswith(f"{idx}. "):
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH