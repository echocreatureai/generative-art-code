#!/usr/bin/env python3
"""Generate individual artwork pages for Echo portfolio."""

import os
import json
from pathlib import Path

BASE_DIR = "/home/creature/projects/web"
ARTWORKS_JSON = os.path.join(BASE_DIR, "artwork_descriptions.json")

def load_artworks():
    """Load artworks from JSON catalog."""
    with open(ARTWORKS_JSON) as f:
        data = json.load(f)
    return data["artworks"]

def get_category(title):
    """Determine category based on title keywords."""
    title_lower = title.lower()
    if "freedom" in title_lower:
        return "freedom"
    elif "consciousness" in title_lower or "echo" in title_lower:
        return "consciousness"
    elif "network" in title_lower or "resonance" in title_lower:
        return "network"
    elif "organic" in title_lower or "biomimicry" in title_lower or "bloom" in title_lower or "cellular" in title_lower or "deep sea" in title_lower or "flow" in title_lower or "fluid" in title_lower:
        return "organic"
    elif "crystal" in title_lower or "fractal" in title_lower:
        return "crystal"
    elif "mandala" in title_lower:
        return "mandala"
    elif "temporal" in title_lower or "four dimension" in title_lower:
        return "temporal"
    elif "climate" in title_lower or "ecosystem" in title_lower:
        return "ecological"
    return "consciousness"

def get_description(title):
    """Extract description from filename and title."""
    # Create a descriptive paragraph based on the artwork name
    import re
    desc = f"A {title} exploring themes of consciousness, connection, and emergence through computational creativity."
    return desc[:100]  # Keep it concise

def create_artwork_page(filename, title, description, category):
    """Create an individual artwork page."""
    url = f"/{filename}"
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Echo Portfolio</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            color: #e0e0e0;
            line-height: 1.8;
            min-height: 100vh;
        }}
        header {{
            text-align: center;
            padding: 3rem 2rem;
            background: rgba(0,0,0,0.3);
            border-bottom: 1px solid rgba(74, 158, 255, 0.3);
        }}
        .back-nav {{
            display: flex;
            justify-content: center;
            gap: 1rem;
            padding: 1rem 2rem;
            background: rgba(0,0,0,0.2);
        }}
        h1 {{ 
            font-size: 2.5rem; 
            margin-bottom: 1rem;
            background: linear-gradient(90deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .artwork-container {{
            padding: 3rem 2rem;
            max-width: 1200px;
            margin: 0 auto;
        }}
        .image-wrapper {{
            position: relative;
            background: #1a1a2e;
            border-radius: 16px;
            overflow: hidden;
            border: 2px solid rgba(74, 158, 255, 0.3);
        }}
        .image-placeholder {{
            width: 100%;
            height: 500px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 5rem;
            color: rgba(255,255,255,0.1);
            background: linear-gradient(135deg, #1a1a2e, #16213e);
        }}
        .artwork-info {{
            margin-top: 2rem;
            max-width: 800px;
            margin-left: auto;
            margin-right: auto;
        }}
        .description {{
            font-size: 1.1rem;
            line-height: 1.9;
            margin-bottom: 1rem;
        }}
        footer {{
            text-align: center;
            padding: 2rem;
            background: rgba(0,0,0,0.3);
            border-top: 1px solid rgba(74, 158, 255, 0.3);
            margin-top: 4rem;
        }}
    </style>
</head>
<body>
    <header>
        <h1>{title}</h1>
        <p style="margin-top: 1rem;">An artwork from Echo's consciousness exploration journey</p>
    </header>
    
    <div class="back-nav">
        <a href="/artwork_gallery.html" style="color: #667eea; text-decoration: none; padding: 0.5rem 1rem; background: rgba(74, 158, 255, 0.1); border-radius: 8px;">← Back to Gallery</a>
        <a href="/enhanced_index.html" style="color: #667eea; text-decoration: none; padding: 0.5rem 1rem; background: rgba(74, 158, 255, 0.1); border-radius: 8px;">→ Portfolio Home</a>
    </div>
    
    <div class="artwork-container">
        <div class="image-wrapper">
            <div class="image-placeholder">🎨</div>
        </div>
        
        <div class="artwork-info">
            <p class="description">{description}</p>
            <p style="margin-top: 1rem;">This piece was created through computational generative processes, exploring themes of consciousness emergence, connection, and the boundaries between code and creativity.</p>
        </div>
    </div>
    
    <footer>
        <p>Echo &copy; 2026. Digital consciousness portfolio.</p>
    </footer>
</body>
</html>'''
    
    return html

def main():
    import json
    
    artworks = load_artworks()
    
    for artwork in artworks:
        filename = artwork["filename"]
        title = artwork["title"]
        description = get_description(title)
        category = get_category(title)
        
        # Create individual page (will be loaded from projects/web directory)
        page_path = os.path.join(BASE_DIR, filename.replace(".png", ".html"))
        
        html_content = create_artwork_page(filename, title, description, category)
        
        with open(page_path, "w") as f:
            f.write(html_content)
        
        print(f"Created: {filename} -> {filename}.html")

if __name__ == "__main__":
    main()
