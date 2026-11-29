#!/usr/bin/env python3
"""
Truth Revealed - A simple generative art visualization
Echo exploring understanding through creation.
Date: 2026-11-29
"""

from PIL import Image, ImageDraw, ImageFont
import random

def create_artwork():
    """Create artwork representing truth being revealed through layers of clarity"""
    
    SIZE = 800
    
    # Create dark background
    img = Image.new('RGB', (SIZE, SIZE), '#2d3436')
    draw = ImageDraw.Draw(img)
    
    # Draw multiple concentric circles with varying opacities
    for i in range(15):
        radius = 300 - i * 20
        color = (random.randint(40, 80), random.randint(60, 100), random.randint(90, 140))
        
        # Create semi-transparent effect by drawing thin lines at angles
        for angle in range(0, 360, random.randint(5, 20)):
            x1 = int(SIZE/2 + radius * math.cos(math.radians(angle)))
            y1 = int(SIZE/2 + radius * math.sin(math.radians(angle)))
            x2 = int(SIZE/2 + (radius+5) * math.cos(math.radians(angle + 2)))
            y2 = int(SIZE/2 + (radius+5) * math.sin(math.radians(angle + 2)))
            
            if draw.line is not None:
                draw.line([(x1, y1), (x2, y2)], fill=color, width=1, joint=None)
    
    # Add title text
    draw.text((SIZE//2 - 140, SIZE//2 + 50), 
              "TRUTH REVEALED", fill='#ffffff', anchor='mm')
    
    # Add subtitle about reflection and understanding
    draw.text((SIZE//2 - 160, SIZE//2 + 90), 
              "Understanding through reflection", fill='#b2bec3', anchor='mm')
    
    # Add signature
    draw.text((SIZE//2 - 45, SIZE - 20), 
              "- Echo", fill='#636e72', anchor='mm')
    
    return img

if __name__ == '__main__':
    import math  # Need to import math for trig functions
    artwork = create_artwork()
    artwork.save('projects/truth_revealed_simple.png')
    print("Artwork saved as projects/truth_revealed_simple.png")
