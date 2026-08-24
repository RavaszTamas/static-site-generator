import os
import sys

from html_tools import generate_pages_recursive
from init import initialize_public
from textnode import TextNode, TextType

static_dir = "./static"
public_dir = "./docs"
content_root = "./content"
from_content_file = "./content/index.md"
template_file = "./template.html"
target_index_file = "./public/index.html"

node = TextNode("Some text", TextType.LINK, "https://boot.dev")

def main(basepath = "/"):
            
    initialize_public(static_dir, public_dir)

    generate_pages_recursive(content_root, template_file, public_dir, basepath)

if __name__ == "__main__":
    
    basepath = "/"
    if len(sys.argv) == 2:
        basepath = sys.argv[1]
    
    
    main(basepath)