from typing import Dict, List


class HtmlNode:
    def __init__(self, tag:str|None = None, value:str|None = None, children:List['HtmlNode']|None = None, props:Dict|None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("NOT IMPLEMENTED!")
    
    def props_to_html(self):
        if self.props is None:
            return ""        
        
        if len(self.props) == 0:
            return ""
        
        return " " + " ".join([f"{k}=\"{v}\"" for k,v in self.props.items()]) + " "