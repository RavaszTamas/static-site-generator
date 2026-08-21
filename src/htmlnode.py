from typing import Dict, List


class HtmlNode:
    def __init__(self, tag:str|None = None, value:str|None = None, children:List['HtmlNode']|None = None, props:Dict|None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("NOT IMPLEMENTED!")
    
    def __repr__(self):
        return f"tag={self.tag}, value={self.value}, children={self.children}, props={self.props}"
    
    def props_to_html(self):
        if self.props is None:
            return ""        
        
        if len(self.props) == 0:
            return ""
        
        items =  " ".join([f"{k}=\"{v}\"" for k,v in self.props.items()])
        
        if len(items) == 0:
            return ""
        
        return " " + items
    
class LeafNode(HtmlNode):
    
    def __init__(self, tag:str, value:str, props = None):
        super().__init__(tag, value, None, props)
    
    def to_html(self):
        if self.tag == None:
            return self.value
        val = self.value or ""
        return f"<{self.tag}{self.props_to_html()}>{val}</{self.tag}>"
    
    def __repr__(self):
        return f"tag={self.tag}, value={self.value}, props={self.props}"


class ParentNode(HtmlNode):
    
    def __init__(self, tag:str, children:List['HtmlNode'] , props = None):
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        
        if self.tag is None:
            raise ValueError("Missing tag")
        
        if self.children is None or not self.children:
            raise ValueError("Missing children")
        children = "".join([node.to_html() for node in self.children])
        return f"<{self.tag}{self.props_to_html()}>{children}</{self.tag}>"
    
    def __repr__(self):
        return f"tag={self.tag}, value={self.value}, props={self.props}"
