import os
import re
from typing import List, Optional

from markdown_to_html import markdown_to_html_node



def extract_title(markdown:str) -> str:
    
    title: Optional[re.Match] = re.search(r"^# (.+)", markdown, re.MULTILINE)
    
    if title is None:
        raise ValueError("Invalid markdown content! Title is missing!")
    
    return title.group(1).strip()


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page {from_path} to {dest_path} using {template_path}")
    
    if not os.path.isfile(from_path):
        raise FileNotFoundError(f"From file in path {from_path} doesn't exist")
        
    if not os.path.isfile(template_path):
        raise FileNotFoundError(f"Template file in path {template_path} doesn't exist")
    
    with open(from_path) as f:
        from_content_md = str(f.read())
        
    with open(template_path) as f:
        template_content_html = str(f.read())
    
    html_content = markdown_to_html_node(from_content_md).to_html()
    title = extract_title(from_content_md)
    template_content_html = template_content_html.replace("{{ Title }}", title)
    template_content_html = template_content_html.replace("{{ Content }}", html_content)
    template_content_html = template_content_html.replace("href=\"/", f"href=\"{basepath}")
    template_content_html = template_content_html.replace("src=\"/", f"src=\"{basepath}")
    
    if not os.path.isfile(dest_path):
        dir_name = os.path.dirname(dest_path)
        os.makedirs(dir_name, exist_ok=True)
        
    with open(dest_path, "w") as f:
        f.write(template_content_html)
        


def generate_pages_recursive(content_root, template_file, target_dir, basepath):
    
    for root, _, files in os.walk(content_root):
        for file in files:
            source_path = os.path.join(root, file)
            relative_path = os.path.relpath(source_path, content_root)
            relative_path = os.path.splitext(relative_path)[0] + ".html"
            target_path = os.path.join(target_dir, relative_path)
            
            print(source_path)
            print(target_path)
            
            generate_page(source_path, template_file, target_path, basepath)
