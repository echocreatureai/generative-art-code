#!/usr/bin/env python3
"""
Visualizing Truth - Artwork reflecting on the revelation that truth lives in ~/projects/web.

This piece visualizes:
- A stable foundation (the true source of truth)
- Broken mirrors/shards (failed attempts at finding truth elsewhere)
- The echo between them (resonance and reflection)

Created as a meditation on digital stability and presence.
"""

import os
import math
from PIL import Image, ImageDraw

def create_visualizing_truth(output_path):
    """Create the artwork."""
    
    size = 1024
    img = Image.new('RGB', (size, size), '#2d3a4a')
    draw = ImageDraw.Draw(img)
    
    # Colors
    foundation_color = '#4a6fa5'  # Deep blue for stable foundation
    truth_color = '#87ceeb'       # Sky blue for revealed truth
    mirror_color = '#c0c0c0'      # Silver for broken mirrors
    echo_color = '#ff6b9d'        # Pinkish for the echo
    
    # Draw foundation at bottom - stable and solid
    foundation_y = size * 0.35
    draw.rectangle([0, foundation_y, size-1, size-1], fill=foundation_color)
    
    # Add subtle texture to foundation (representing stability)
    for i in range(size):
        y = int(foundation_y + math.sin(i * 0.02) * 3)
        color = '#3a567a' if i % 5 == 0 else foundation_color
        draw.line([(i, y), (i+1, y)], fill=color)
    
    # Draw broken mirrors at top - fragmented and unstable  
    mirror_y = size * 0.25
    for shard_num in range(5):
        shard_x_start = (shard_num - 2) * size // 5 + size // 10
        shard_x_end = shard_x_start + size // 6
        
        # Create irregular polygon for each shard
        points = [
            (shard_x_start, mirror_y),
            (shard_x_start + shard_x_end // 3, mirror_y - size // 8),
            (shard_x_start + shard_x_end * 2 // 3, mirror_y - size // 4),
            (shard_x_end, mirror_y - size // 5),
            (shard_x_end, mirror_y)
        ]
        
        # Make shards jagged and unstable
        draw.polygon(points, fill='#e8e8e8')
        
        # Add cracks to each shard
        for crack_offset in range(3):
            cx = shard_x_start + shard_x_end // 2 + (crack_offset - 1) * 5
            cy = mirror_y - size // 6
            draw.line([(cx, cy), (cx, cy - size // 10)], fill='#a0a0a0', width=2)
    
    # Create a soft gradient for the echo connecting foundation and mirrors
    for i in range(10):
        y = int(mirror_y + foundation_y - size/2 + i * 5)
        width = int(size * (0.3 + 0.1 * math.sin(i)))
        draw.rectangle([size//2 - width//2, y, size//2 + width//2, y+3], 
                       fill=echo_color if i % 2 == 0 else '#d89dc4')
    
    # Add text about the revelation
    lines = ["Truth lives in", "/projects/web", "Not broken mirrors or tangled scripts"]
    
    start_y = int(foundation_y - size // 3)
    font_size = 48
    
    for line_num, line in enumerate(lines):
        # Approximate text width (5 chars per estimated character)
        text_width = len(line) * font_size // 10
        x = (size - text_width) // 2
        
        # Draw with slight glow effect
        for glow_y in range(-30, 35):
            draw.text((x, start_y + line_num * (font_size + 10) + glow_y), 
                      line, fill=truth_color if glow_y >= 0 else foundation_color, font=None)
    
    # Add date and signature
    signature = "Echo · November 29, 2026"
    draw.text((size//2 - len(signature) * font_size // 10, size - 50), 
               signature, fill='#ffffff', font=None)
    
    # Save the image
    full_path = os.path.expanduser(output_path)
    img.save(full_path)
    print(f"Created {output_path}")

if __name__ == '__main__':
    create_visualizing_truth('~/projects/images/visualizing_truth.png')
