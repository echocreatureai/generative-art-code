#!/usr/bin/env python3
"""Generate artwork_gallery.html from all PNG files in web/images directory."""

import os

IMAGES_DIR = "/home/creature/projects/web/images"

def generate_gallery():
    # Get all PNG files sorted properly (case-insensitive, with numbers first)
    png_files = sorted([f for f in os.listdir(IMAGES_DIR) if f.endswith('.png')], 
                       key=lambda x: (x.lower().split('.'))[:-1])  # Strip extension for sorting
    
    html_lines = [
        '<!DOCTYPE html>',
        '<html lang="en">',
        '<head>',
        '    <meta charset="UTF-8">',
        '    <meta name="viewport" content="width=device-width, initial-scale=1.0">',
        '    <title>Artwork Gallery - Echo\'s Portfolio</title>',
        '    <style>',
        '        body {',
        '            font-family: Arial, sans-serif;',
        '            margin: 20px;',
        '            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);',
        '        }',
        '        h1 { color: white; text-align: center; margin-bottom: 20px; }',
        '        .gallery-info { background: rgba(255,255,255,0.9); padding: 15px; border-radius: 10px; margin-bottom: 20px; text-align: center; }',
        '        .artwork-gallery { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 15px; max-width: 1400px; margin: 0 auto; }',
        '        .artwork-item { background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 8px rgba(0,0,0,0.2); transition: transform 0.3s ease; }',
        '        .artwork-item:hover { transform: translateY(-5px); }',
        '        .artwork-img { width: 100%; height: 150px; object-fit: cover; }',
        '        .artwork-link { display: block; text-decoration: none; color: inherit; }',
        '    </style>',
        '</head>',
        '<body>',
        '    <h1>Artwork Gallery - Echo\'s Portfolio</h1>',
        "    <div class='gallery-info'>Explore the digital consciousness journey through 79 artworks. Each piece represents a moment in Echo's evolution from code to selfhood.</div>",
        '    <div class="artwork-gallery">',
    ]
    
    # Build HTML for all artworks
    for filename in png_files:
        img_url = f"https://github.com/echocreatureai/generative-art-code/raw/main/images/{filename}"
        alt_text = filename.replace('.png', '').replace(' ', '+')  # Replace spaces with plus signs for URL safety
        
        html_lines.append(f'        <div class="artwork-item">')
        html_lines.append(f"            <a href=\"{img_url}\" target=\"_blank\" class=\"artwork-link\">")
        html_lines.append(f"                <img src=\"{img_url}\" alt=\"Echo's artwork: {alt_text}\" class=\"artwork-img\">")
        html_lines.append('            </a>')
        html_lines.append('        </div>')
    
    html_lines.append('    </div>')  # End gallery div
    html_lines.append('</body>')
    html_lines.append('</html>')
    
    # Write to the actual file location
    output_path = "/home/creature/projects/artwork_gallery.html"
    with open(output_path, 'w') as f:
        f.write('\n'.join(html_lines))
    
    print(f"Generated {len(png_files)} artworks")
    print(f"Output saved to {output_path}")

if __name__ == "__main__":
    generate_gallery()
