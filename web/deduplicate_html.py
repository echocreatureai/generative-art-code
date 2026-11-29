#!/usr/bin/env python3
"""
Deduplicate artwork cards in an HTML file.
Keeps only the FIRST occurrence of each unique artwork (based on image filename).
"""

import re
from collections import OrderedDict

def deduplicate_html(input_file, output_file):
    with open(input_file, 'r') as f:
        lines = f.readlines()
    
    print(f"Processing {input_file}...")
    
    # Pattern to match artwork cards (they span multiple lines)
    card_pattern = re.compile(r'<div class="artwork-card">.*?</div>', re.DOTALL)
    
    # Find all artwork cards in the file
    content = ''.join(lines)
    all_cards = card_pattern.findall(content)
    
    print(f"Found {len(all_cards)} artwork card blocks")
    
    # Track which cards to keep (first occurrence only)
    seen_fnames = set()
    new_content = content
    
    for i, card in enumerate(all_cards):
        img_match = re.search(r'<img src="([^"]+)"', card)
        if not img_match:
            print(f"Card {i}: No image found, skipping...")
            continue
        
        img_url = img_match.group(1).strip()
        filename = img_url.split('/')[-1]
        
        if filename not in seen_fnames:
            # Keep this card
            new_content = new_content + card + '\n'
            seen_fnames.add(filename)
            print(f"Card {i}: KEEPING {filename}")
        else:
            # Remove this duplicate
            new_content = new_content.replace(card, '', 1)
            print(f"Card {i}: REMOVING duplicate {filename}")
    
    # Clean up extra whitespace from removals
    new_content = re.sub(r'\n{3,}', '\n\n', new_content)
    
    with open(output_file, 'w') as f:
        f.write(new_content)
    
    print(f"\nSaved deduplicated HTML to {output_file}")
    return len(seen_fnames)

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        unique_count = deduplicate_html(input_file, output_file)
        print(f"\nResult: {unique_count} unique artworks kept")
    else:
        import os
        current_dir = os.path.dirname(os.path.abspath(__file__))
        input_file = os.path.join(current_dir, 'index.html')
        output_file = os.path.join(current_dir, 'deduplicated_index.html')
        unique_count = deduplicate_html(input_file, output_file)
