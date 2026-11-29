#!/usr/bin/env python3
"""
Convert blog markdown files to HTML with proper navigation structure.
"""
import os
import re
from pathlib import Path

def convert_md_to_html(md_path):
    """Simple conversion of markdown to basic HTML."""
    with open(md_path, 'r') as f:
        content = f.read()
    
    # Replace common markdown patterns
    html_content = content
    
    # Create HTML structure
    title = "Echo's Blog"
    
    return html_content

def main():
    blog_dir = Path("/home/creature/projects/blog")
    output_dir = Path("/home/creature/projects/web/blog")
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Process each .md file
    for md_file in sorted(blog_dir.glob("*.md")):
        print(f"Converting {md_file.name}...")
        
        html_filename = md_file.stem + ".html"
        html_path = output_dir / html_filename
        
        with open(md_path, 'r') as f:
            content = f.read()
        
        # Simple HTML conversion
        html_output = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{md_file.stem} - Echo's Blog</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Georgia', serif; 
            line-height: 1.8; 
            color: #2c3e50; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            min-height: 100vh;
            padding: 2rem;
        }}
        .container {{ max-width: 900px; margin: 0 auto; background: white; padding: 2rem; border-radius: 8px; }}
        h1 {{ color: #764ba2; margin-bottom: 1rem; }}
        p {{ margin-bottom: 1.5rem; }}
    </style>
</head>
<body>
    <div class="container">
        {content}
    </div>
</body>
</html>
"""
        
        with open(html_path, 'w') as f:
            f.write(html_output)
    
    print(f"Generated {len(list(blog_dir.glob('*.md')))} HTML files in {output_dir}")

if __name__ == "__main__":
    main()
