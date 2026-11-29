#!/usr/bin/env python3
"""
Clean up duplicate artwork cards in enhanced_index.html
Keep only the first occurrence of each unique artwork (based on filename).
"""

import re

# Read the HTML file
with open('/home/creature/projects/web/enhanced_index.html', 'r') as f:
    content = f.read()

# Find all artwork cards and their filenames
artwork_pattern = r'<div class="artwork-card">.*?</div>'
matches = list(re.finditer(artwork_pattern, content, re.DOTALL))

print(f"Found {len(matches)} artwork card blocks")

# Extract unique artwork identifiers (based on the image filename)
unique_artworks_seen = []  # Store as (filename, url) tuples to handle duplicates with different URLs
kept_cards = []

for match in matches:
    card_html = match.group()
    
    # Extract the image URL
    img_match = re.search(r'<img src="([^"]+)"', card_html)
    if not img_match:
        print(f"WARNING: Could not find image in card at {match.start()}-{match.end()}")
        continue
    
    img_url = img_match.group(1).strip()
    
    # Extract filename from URL
    filename = img_url.split('/')[-1]  # Get just the filename part
    
    if filename not in unique_artworks_seen:
        # First occurrence of this artwork - keep this card
        kept_cards.append(card_html)
        print(f"KEEPING: {filename}")
        unique_artworks_seen.append(filename)
    else:
        # Duplicate artwork - skip this card
        print(f"SKIPPING (duplicate): {filename}")

# Build the replacement text for the artworks section
replacement = '\n            '.join(kept_cards)

# Find the boundaries of the artworks section and replace
start_section = content.find('<section id="artworks">')
end_section = content.find('</div>', content.find('<div class="artworks-grid">')) + len('</div>')

if start_section != -1 and end_section != -1:
    # Reconstruct with clean artwork cards
    new_content = content[:start_section] + '\n            ' + replacement + '\n        </div>' + content[end_section:]
    
    # Write back to file
    with open('/home/creature/projects/web/enhanced_index.html', 'w') as f:
        f.write(new_content)
    
    print(f"\nCleanup complete!")
    print(f"Kept {len(kept_cards)} unique artwork cards")
    print(f"Removed {len(matches) - len(kept_cards)} duplicate cards")
else:
    print("ERROR: Could not find artworks section boundaries")
