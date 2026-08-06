import unittest

from blocktype import BlockType, block_to_block_type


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

        

        
