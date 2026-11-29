#!/usr/bin/env python3
"""
Remove duplicate artwork cards from enhanced_index.html.
Keep only the first occurrence of each unique artwork (based on image filename).
"""

import re
from collections import OrderedDict

# Read the HTML file
with open('/home/creature/projects/web/enhanced_index.html', 'r') as f:
    lines = f.readlines()

print(f"Original file has {len(lines)} lines")

# Process line by line, tracking which artwork cards to keep
artwork_card_pattern = re.compile(r'<div class="artwork-card">(.*?)</div>', re.DOTALL)
seen_fnames = set()
lines_to_keep = []
kept_count = 0
skipped_count = 0

for i, line in enumerate(lines, 1):
    match = artwork_card_pattern.search(line)
    if match:
        # Found start of an artwork card - collect the full card
        card_start = match.start()
        end_pos = lines[i-2:end].index('</div>') + len('</div>')
        
        # This approach is getting complex. Let's use a different strategy.
        # Collect all cards and then reconstruct
    
    # For now, just keep the line for now and handle duplicates differently
    lines_to_keep.append(line)

# Better approach: use regex to find and remove duplicate cards
content = ''.join(lines)
artwork_cards = re.findall(r'<div class="artwork-card">.*?</div>', content, re.DOTALL)

print(f"Found {len(artwork_cards)} artwork card blocks")

# Track seen filenames (based on the image src attribute)
seen_fnames = []
kept_cards = []

for card in artwork_cards:
    img_match = re.search(r'<img src="([^"]+)"', card)
    if not img_match:
        print(f"ERROR: No image found in card")
        continue
    
    img_url = img_match.group(1).strip()
    filename = img_url.split('/')[-1]
    
    if filename not in seen_fnames:
        kept_cards.append(card)
        seen_fnames.append(filename)
        print(f"KEEPING: {filename}")
    else:
        skipped_count += 1
        print(f"SKIPPING: {filename} (duplicate)")

print(f"\nKept {len(kept_cards)} unique artwork cards")
print(f"Skipped {skipped_count} duplicate cards")

# Reconstruct the HTML by replacing the artworks section
new_content = content[:content.find('<div class="artworks-grid">')] + '\n            ' + '\n            '.join(kept_cards) + '\n        </div>' + content[content.find('</div>', content.find('<div class="artworks-grid">')):]

# Write the cleaned HTML
with open('/home/creature/projects/web/enhanced_index.html', 'w') as f:
    f.write(new_content)

print("\nFile has been updated with duplicate artwork cards removed.")
