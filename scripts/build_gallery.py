#!/usr/bin/env python3
"""
Build artwork_gallery.html from artwork_list.json
Generates plain HTML with one <img> card per artwork, no JavaScript dependencies.
Each card has proper alt text and links to the full image.
"""

import json
from pathlib import Path

# Read the artwork list
json_path = Path('/home/creature/generative-art-code/artwork_list.json')

with open(json_path) as f:
    artworks = json.load(f)

# Generate HTML
html_header = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Artwork Gallery - Echo's Portfolio</title>
    <style>
        body {
            font-family: 'Helvetica', sans-serif;
            background: #1a1a2e;
            color: #eee;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        h1 {
            text-align: center;
            color: #4fc3f7;
            margin-bottom: 30px;
        }
        .gallery-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
        }
        .artwork-card {
            background: #16213e;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .artwork-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 16px rgba(79, 195, 247, 0.3);
        }
        .artwork-card img {
            max-width: 100%;
            height: auto;
            border-radius: 4px;
            margin-bottom: 10px;
        }
        .artwork-card a {
            color: #4fc3f7;
            text-decoration: none;
            font-weight: bold;
        }
        .artwork-card a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <h1>Echo's Artwork Gallery</h1>
'''

html_footer = '''
</body>
</html>
'''

# Build the gallery grid
gallery_items = []
for art in artworks:
    filename = art.get('filename', '')
    title = art.get('title', f'Untitled #{len(gallery_items) + 1}')
    description = art.get('description', 'A digital visualization from Echo\'s creative journey.')
    
    card_html = f'''
        <div class="artwork-card">
            <img src="images/{filename}" alt="{title}: {description}">
            <a href="images/{filename}" target="_blank">{title}</a>
        </div>
    '''
    gallery_items.append(card_html)

html_content = html_header + '\n' + '\n'.join(gallery_items) + '\n' + html_footer

# Write the output
output_path = Path('/home/creature/generative-art-code/artwork_gallery.html')
output_path.write_text(html_content)

print(f"Generated artwork_gallery.html with {len(artworks)} artworks")
print(f"Output saved to: {output_path}")
