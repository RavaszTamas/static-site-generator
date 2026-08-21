import unittest

from markdown_to_html import markdown_to_html_node

class TestMarkdownToHtml(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
        
    def test_header(self):
        md = """###### This is text that _should_ remain

##### the **same** even with inline stuff

#### appleton

### alma

## almafa

# cica
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>This is text that <i>should</i> remain</h6><h5>the <b>same</b> even with inline stuff</h5><h4>appleton</h4><h3>alma</h3><h2>almafa</h2><h1>cica</h1></div>",
        )
    def test_quote(self):
        md = """
> This is a quote
> with _italic_ and **bold**
> spanning multiple lines
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with <i>italic</i> and <b>bold</b> spanning multiple lines</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- First item
- Second **item**
- Third _item_ with `code`
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First item</li><li>Second <b>item</b></li><li>Third <i>item</i> with <code>code</code></li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. First
2. Second with `code`
3. Third with **bold**
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First</li><li>Second with <code>code</code></li><li>Third with <b>bold</b></li></ol></div>",
        )

    def test_all_heading_levels(self):
        md = """
# Heading 1

## Heading 2

### Heading 3

#### Heading 4

##### Heading 5

###### Heading 6
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1</h1><h2>Heading 2</h2><h3>Heading 3</h3><h4>Heading 4</h4><h5>Heading 5</h5><h6>Heading 6</h6></div>",
        )

    def test_heading_not_more_than_six(self):
        # 7 hashes is not a valid heading; should be treated as a paragraph
        md = "####### Not a heading"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>####### Not a heading</p></div>",
        )

    def test_links_and_images(self):
        md = "A [link](https://boot.dev) and an ![alt text](https://boot.dev/img.png) here"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><p>A <a href="https://boot.dev">link</a> and an <img src="https://boot.dev/img.png" alt="alt text"></img> here</p></div>',
        )

    def test_multiple_inline_in_paragraph(self):
        md = "Mixing **bold**, _italic_, and `code` in one line"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>Mixing <b>bold</b>, <i>italic</i>, and <code>code</code> in one line</p></div>",
        )

    def test_mixed_document(self):
        md = """
# Title

An intro paragraph with _emphasis_.

- point one
- point two

> a closing thought
"""

        node = markdown_to_html_node(md)
        html = node.to_html()