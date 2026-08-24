import os
import sys

from html_tools import generate_page
from init import initialize_public
from textnode import TextNode, TextType

static_dir = "./static"
public_dir = "./public"
from_content_file = "./content/index.md"
template_file = "./template.html"
target_index_file = "./public/index.html"

node = TextNode("Some text", TextType.LINK, "https://boot.dev")

def main():
            
    initialize_public(static_dir, public_dir)

    generate_page(from_content_file, template_file, target_index_file)

if __name__ == "__main__":
    main()