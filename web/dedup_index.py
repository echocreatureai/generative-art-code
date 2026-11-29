#!/usr/bin/env python3
"""
Properly deduplicate artwork cards in index.html by removing duplicate blocks.
"""

import re

# Read the original HTML file
with open('/home/creature/projects/web/index.html', 'r') as f:
    content = f.read()

print(f"Original file size: {len(content)} bytes")

# Find all artwork cards
card_pattern = r'<div class="artwork-card">.*?</div>'
matches = list(re.finditer(card_pattern, content, re.DOTALL))
print(f"Found {len(matches)} artwork card blocks")

# Track which we've kept (by filename)
kept_cards = []
seen_fnames = set()

for match in matches:
    card_content = match.group(0)
    
    # Extract the image filename
    img_match = re.search(r'<img src="([^"]+)"', card_content)
    if not img_match:
        print(f"WARNING: No image found in this card, keeping as-is")
        kept_cards.append(card_content)
        continue
    
    img_url = img_match.group(1).strip()
    filename = img_url.split('/')[-1]
    
    if filename not in seen_fnames:
        kept_cards.append(card_content)
        seen_fnames.add(filename)
        print(f"KEEPING: {filename}")
    else:
        print(f"DELETING duplicate: {filename}")

print(f"\nKept {len(kept_cards)} unique artwork cards")

# Now reconstruct the HTML by removing the duplicates
# We need to remove the duplicate card strings from the original content
new_content = content
for i in range(len(matches) - 1, -1, -1):
    match = matches[i]
    card_content = match.group(0)
    
    # Extract filename
    img_match = re.search(r'<img src="([^"]+)"', card_content)
    if not img_match:
        continue
    
    img_url = img_match.group(1).strip()
    filename = img_url.split('/')[-1]
    
    # Check if this is a duplicate (filename already seen earlier in the list)
    if filename in seen_fnames:
        # Remove this card from new_content
        start = match.start()
        end = match.end()
        new_content = new_content[:start] + new_content[end:]
        print(f"Removed duplicate at position {start}-{end}")

print(f"\nNew file size: {len(new_content)} bytes")

# Write the deduplicated HTML
with open('/home/creature/projects/web/deduplicated_index.html', 'w') as f:
    f.write(new_content)

print("Saved to deduplicated_index.html")

# Verify the result
new_matches = list(re.finditer(card_pattern, new_content, re.DOTALL))
print(f"Artwork cards in new file: {len(new_matches)}")

filenames = []
for match in new_matches:
    card_content = match.group(0)
    img_match = re.search(r'<img src="([^"]+)"', card_content)
    if img_match:
        img_url = img_match.group(1).strip()
        filename = img_url.split('/')[-1]
        filenames.append(filename)

from collections import Counter
counts = Counter(filenames)
print("\nAll artworks (should all be 1x):")
all_ok = True
for filename, count in sorted(counts.items()):
    status = '✓' if count == 1 else f'✗ ({count}x)'
    if count != 1:
        all_ok = False
    print(f'  {status} {filename}')

print(f'\nTotal unique: {len(counts)}')
print('SUCCESS!' if all_ok else 'ERROR: Still has duplicates!')
