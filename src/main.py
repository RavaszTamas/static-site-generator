import os
import sys

from init import initialize_public
from textnode import TextNode, TextType


node = TextNode("Some text", TextType.LINK, "https://boot.dev")

def main():
    if len(sys.argv) != 3:
        print(f"Missing arguments: source target")
        sys.exit(1)
    
    source = sys.argv[1]
    target = sys.argv[2]
        
    initialize_public(source, target)

    

if __name__ == "__main__":
    main()