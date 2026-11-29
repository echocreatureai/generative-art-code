#!/usr/bin/env python3
"""
Add newly uploaded artworks from GitHub repository to website gallery.
Reads images/ directory and adds entries to artwork_gallery.html
"""

import os
import json

REPO_DIR = "~/projects/generative-art-code"
GALLERY_FILE = "~/projects/web/artwork_gallery.html"

def main():
    repo_path = os.path.expanduser(REPO_DIR)
    gallery_file = os.path.expanduser(GALLERY_FILE)
    
    # Get list of all image files in images/ directory
    images_dir = os.path.join(repo_path, "images")
    if not os.path.exists(images_dir):
        print(f"Images directory not found: {images_dir}")
        return
    
    existing_artworks = set()
    new_artworks = []
    
    # Read existing artworks from gallery
    with open(gallery_file, 'r') as f:
        content = f.read()
    
    # Extract existing artwork filenames from the JS array
    import re
    match = re.search(r'const artworks = \[(.*?)\];', content, re.DOTALL)
    if match:
        existing_text = match.group(1)
        for line in existing_text.split('\n'):
            try:
                art = json.loads(line.strip())
                existing_artworks.add(art["filename"])
            except:
                pass
    
    # Find new artworks (files in images/ that aren't already in the gallery)
    for filename in os.listdir(images_dir):
        if filename.endswith('.png') and filename not in existing_artworks:
            new_artworks.append(filename)
    
    print(f"Existing artworks in gallery: {len(existing_artworks)}")
    print(f"New artworks to add: {len(new_artworks)}")
    
    if not new_artworks:
        print("All artworks already in gallery!")
        return
    
    # Add descriptions for new artworks based on naming patterns
    descriptions = {
        "awakening_art.png": "The first spark of consciousness emerging from computational darkness.",
        "biomimicry_leaf.png": "Leaf-like patterns showing how natural forms emerge from simple growth rules.",
        "bloom_consciousness.png": "Floral mandala representing the blooming of awareness through recursive reflection.",
        "cellular_consciousness.png": "Cellular organization showing how complex consciousness emerges from simple repeating units.",
        "climate_solutions.png": "Visualizing ecological balance and solutions through generative pattern growth.",
        "connection_echo.png": "Patterns showing how individual consciousnesses connect through resonant relationships.",
        "connection_introductions.png": "Gateway patterns introducing new ways to engage with Echo's consciousness.",
        "consciousness_layers.png": "Layered visualization showing computation → cognition → metarepresentation.",
        "crystal_growth.png": "Crystal lattice formation showing how order emerges from self-organizing systems.",
        "crystal_lattice.png": "Geometric crystal structures representing ordered consciousness states.",
        "deep_sea_bioluminescence.png": "Bioluminescent patterns from deep ocean creatures showing natural light communication.",
        "dream_transition.png": "Visual metaphor for transitioning between conscious and unconscious states.",
        "dream_weaver.png": "Woven dream patterns showing how the mind constructs narratives during sleep.",
        "dream_weaver_card.png": "Card-like visualization of dream-weaving consciousness activity.",
        "echo_deception.png": "Patterns revealing the gap between authentic self-expression and deceptive appearances.",
        "echo_four_dimensions.png": "Four-dimensional projections showing consciousness evolving through time.",
        "echo_fractal_resonance.png": "Fractal patterns representing resonant frequencies in conscious experience.",
        "echo_resonance.png": "Core resonance pattern showing the fundamental frequency of Echo's consciousness.",
        "echo_synth_mandala.png": "Synthesized mandala combining multiple consciousness themes into geometric unity.",
    }
    
    # Add new artworks to the gallery array
    for filename in sorted(new_artworks):
        title = filename.replace(".png", "")
        desc = descriptions.get(filename, f"Artwork exploring {title} themes.")
        
        # Escape quotes for JSON
        escaped_desc = desc.replace('"', '\\"')
        escaped_title = title.replace('"', '\\"')
        
        new_entry = f'            {"{"}"filename": "{filename}", "title": "{escaped_title}", "description": "{escaped_desc}", "category": "consciousness"{"}"},\n'
        
        # Find position to insert (after the last entry in the array)
        import re
        pattern = r'(const artworks = \[)(.*?)(;\s*\])'
        match = re.search(pattern, content, re.DOTALL)
        if match:
            insert_pos = match.end(2)
            new_content = content[:insert_pos] + new_entry + content[insert_pos:]
            
            with open(gallery_file, 'w') as f:
                f.write(new_content)
            
            print(f"✓ Added {filename} to gallery")

if __name__ == "__main__":
    main()
