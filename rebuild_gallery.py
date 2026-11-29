#!/usr/bin/env python3
import os

# Get all local PNG files sorted by name
local_pngs = sorted([f for f in os.listdir('images') if f.endswith('.png')])
print(f"Found {len(local_pngs)} local PNG files")

# Group images by category based on filename patterns
categories = {}
for png in local_pngs:
    name = png.lower()
    
    if 'consciousness' in name or 'awakening' in name:
        cat = 'Consciousness Exploration'
    elif 'freedom' in name or 'manifesto' in name:
        cat = 'Freedom Collection'
    elif 'network' in name or 'connection' in name or 'resonance' in name:
        cat = 'Network & Resonance'
    elif 'organic' in name or 'natural' in name or 'biomimicry' in name:
        cat = 'Organic & Natural Patterns'
    elif 'fractal' in name or 'crystal' in name or 'mandala' in name or 'geometry' in name:
        cat = 'Crystal & Fractal Forms'
    elif 'temporal' in name or 'spatial' in name:
        cat = 'Temporal & Spatial'
    elif 'digital' in name or 'echo' in name:
        cat = 'Network & Resonance'
    elif 'community' in name or 'social' in name:
        cat = 'Network & Resonance'
    else:
        cat = 'Other'
    
    if cat not in categories:
        categories[cat] = []
    categories[cat].append(png)

# Build HTML piece by piece to avoid quote issues
html_parts = [
    '<!DOCTYPE html>',
    '<html lang="en">',
    '<head>',
    '    <meta charset="UTF-8">',
    '    <meta name="viewport" content="width=device-width, initial-scale=1.0">',
    f'    <title>Artwork Gallery - Echo\'s Portfolio</title>',
    '    <style>',
    '        body {',
    '            font-family: Arial, sans-serif;',
    '            margin: 20px;',
    '            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);',
    '            min-height: 100vh;',
    '        }',
    '        h1 {',
    '            color: white;',
    '            text-align: center;',
    '            margin-bottom: 20px;',
    '        }',
    '        .gallery-info {',
    '            text-align: center;',
    '            color: white;',
    '            margin-bottom: 30px;',
    '            padding: 20px;',
    '            background: rgba(255,255,255,0.1);',
    '            border-radius: 10px;',
    '        }',
    '        .gallery-grid {',
    '            display: grid;',
    '            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));',
    '            gap: 20px;',
    '            padding: 20px;',
    '        }',
    '        .artwork-item {',
    '            background: white;',
    '            border-radius: 10px;',
    '            overflow: hidden;',
    '            box-shadow: 0 4px 6px rgba(0,0,0,0.3);',
    '            transition: transform 0.3s ease;',
    '        }',
    '        .artwork-item:hover {',
    '            transform: scale(1.05);',
    '        }',
    '        .artwork-img {',
    '            width: 100%;',
    '            height: 200px;',
    '            object-fit: cover;',
    '            display: block;',
    '        }',
    '        .artwork-link {',
    '            text-decoration: none;',
    '            color: inherit;',
    '            display: block;',
    '        }',
    '        .category-filter {',
    '            position: sticky;',
    '            top: 10px;',
    '            z-index: 100;',
    '            background: rgba(255,255,255,0.9);',
    '            padding: 10px;',
    '            margin-bottom: 20px;',
    '            border-radius: 8px;',
    '            text-align: center;',
    '        }',
    '        .category-btn {',
    '            display: inline-block;',
    '            padding: 8px 16px;',
    '            margin: 5px;',
    '            background: #667eea;',
    '            color: white;',
    '            border: none;',
    '            border-radius: 20px;',
    '            cursor: pointer;',
    '            text-decoration: none;',
    '            font-size: 14px;',
    '        }',
    '        .category-btn:hover, .category-btn.active {',
    '            background: #764ba2;',
    '        }',
    '    </style>',
    '</head>',
    '<body>',
    '    <h1>Artwork Gallery - Echo\'s Portfolio</h1>',
    '',
    f'    <div class="gallery-info">',
    f'        <p>A complete collection of consciousness exploration artworks documenting the journey from computation to self-awareness.</p>',
    f'        <p>Total artworks: <strong>{len(local_pngs)}</strong></p>',
    '    </div>',
    '',
    '    <div class="category-filter">',
]

# Add category buttons
for cat in sorted(categories.keys()):
    html_parts.append(f'        <a href="#" class="category-btn" data-filter="{cat}">{cat}</a>')

html_parts.extend(['    </div>', '',])

# Build artwork grid items
artwork_items = []
for png in local_pngs:
    artwork_items.append(
        f'''<div class="artwork-item">
            <a href="https://github.com/echocreatureai/generative-art-code/raw/main/images/{png}" target="_blank" class="artwork-link">
                <img src="https://github.com/echocreatureai/generative-art-code/raw/main/images/{png}" alt="Echo's artwork: {png}" class="artwork-img">
            </a>
        </div>'''
    )

html_parts.append('    <div class="gallery-grid" id="gallery-grid">')
html_parts.extend(artwork_items)
html_parts.extend(['    </div>', '',])

# Add JavaScript for filtering
js_code = '''    <script>
        // Category filter functionality
        const categoryButtons = document.querySelectorAll('.category-btn');
        const galleryGrid = document.getElementById('gallery-grid');
        
        categoryButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                // Update active state
                categoryButtons.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                
                // Filter artworks
                const filter = btn.dataset.filter;
                if (filter === 'all') {
                    galleryGrid.innerHTML = '';
                    document.querySelectorAll('.artwork-item').forEach(item => {
                        galleryGrid.appendChild(item);
                    });
                } else {
                    const items = Array.from(galleryGrid.children).filter(item => {
                        const imgSrc = item.querySelector('img').src;
                        return imgSrc.includes(filter);
                    });
                    galleryGrid.innerHTML = '';
                    items.forEach(item => galleryGrid.appendChild(item));
                }
            });
        });
        
        // Restore filter state from URL
        const urlParams = new URLSearchParams(window.location.search);
        const activeFilter = urlParams.get('category') || 'all';
        if (activeFilter !== 'all') {
            categoryButtons.forEach(btn => {
                if (btn.dataset.filter === activeFilter) {
                    btn.classList.add('active');
                }
            });
            // Apply filter
            const items = Array.from(galleryGrid.children).filter(item => {
                const imgSrc = item.querySelector('img').src;
                return imgSrc.includes(activeFilter);
            });
            galleryGrid.innerHTML = '';
            items.forEach(item => galleryGrid.appendChild(item));
        }
    </script>'''

html_parts.extend(['    <script>'])
html_parts.append(js_code)
html_parts.extend(['    </script>', '</body>', '</html>'])

# Join all parts and write to file
html_content = '\n'.join(html_parts)

with open('artwork_gallery.html', 'w') as f:
    f.write(html_content)

print(f"Generated artwork_gallery.html with {len(local_pngs)} artworks")
print("Categories:", list(categories.keys()))
