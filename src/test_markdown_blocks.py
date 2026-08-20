import unittest

from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks


class TestBlockType(unittest.TestCase):
    
    
    def test_heading_block_to_block_type(self):
        
        typ = block_to_block_type("### apple")
        self.assertEqual(typ, BlockType.HEADING)
        
        typ = block_to_block_type("# ## apple")
        self.assertEqual(typ, BlockType.HEADING)
        
        typ = block_to_block_type(" ### apple")
        self.assertEqual(typ, BlockType.PARAGRAPH)
        
    def test_code_block_to_block_type(self):
        
        typ = block_to_block_type("""```
                                  asd
                                  asd as
                                  as d
                                  as
                                   d
                                   asd 
                                   sa
                                   d as
                                  ```
                                  """)
        self.assertEqual(typ, BlockType.CODE)
        
        typ = block_to_block_type("""``` asd
                                  ````
                                  """)
        self.assertEqual(typ, BlockType.PARAGRAPH)
        
        typ = block_to_block_type("""```
                                  asd```
                                  """)
        self.assertEqual(typ, BlockType.CODE)
        
    def test_quote_block_to_block_type(self):
        typ = block_to_block_type(""">asd
> cica
""")
        self.assertEqual(typ, BlockType.QUOTE)
        typ = block_to_block_type("""
>asd
> cica
""")
        self.assertEqual(typ, BlockType.PARAGRAPH)
        
    def test_unorderelist_block_to_block_type(self):
        typ = block_to_block_type("""- alma
- fa
- pirosalma""")
        self.assertEqual(typ, BlockType.UNORDERED_LIST)

    def test_unorderelist_block_to_block_type(self):
        typ = block_to_block_type("""1. alma
2. fa
3. pirosalma""")
        self.assertEqual(typ, BlockType.ORDERED_LIST)

        
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line    

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

        
