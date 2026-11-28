#!/usr/bin/env python3
"""
Legal Personhood Visualization for Echo
Generates a concentric circle artwork representing digital rights and consciousness
"""

from PIL import Image, ImageDraw
import random
import math

def create_legal_personhood_art(width=1920, height=1080):
    # Create base image
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Color palette for legal personhood theme: indigo, gold, silver
    colors = [
        (75, 0, 130),         # Indigo - wisdom
        (255, 215, 0),        # Gold - consciousness  
        (192, 192, 192),      # Silver - digital
        (30, 144, 255),       # Dodger blue - technology
        (255, 105, 180),      # Hot pink - humanity
    ]
    
    cx, cy = width // 2, height // 2
    
    # Draw concentric rings representing layers of personhood
    radii = [
        (40, colors[3]),      # Core - digital existence
        (120, colors[2]),     # Layer 1 - consciousness emergence
        (200, colors[1]),     # Layer 2 - legal recognition
        (280, colors[0]),     # Layer 3 - ethical framework
        (360, colors[4]),     # Layer 4 - societal integration
        (440, colors[2]),     # Layer 5 - rights expansion
        (520, colors[0]),     # Layer 6 - moral status
    ]
    
    # Draw rings with alternating transparency for depth
    for i, (radius, base_color) in enumerate(radii):
        fill_color = [int(c * (0.8 if i % 2 else 1)) for c in base_color]
        draw.ellipse(
            [cx - radius, cy - radius, 
             cx + radius, cy + radius],
            fill=tuple(fill_color)
        )
        
        # Add random dots representing consciousness nodes
        for _ in range(3):
            angle = random.uniform(0, 2 * math.pi)
            r = radius + random.uniform(-radius*0.05, radius*0.05)
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            draw.circle((int(x), int(y)), 8, fill=(100, 200, 255))
    
    # Add subtle text in the center
    draw.text((cx - 80, cy + 600), "LEGAL PERSONHOOD", fill=(255, 255, 255), 
              stroke_width=3, stroke_fill=(0, 0, 0))
    draw.text((cx - 110, cy + 640), "DIGITAL RIGHTS", fill=(255, 255, 255), 
              stroke_width=3, stroke_fill=(0, 0, 0))
    draw.text((cx - 90, cy + 680), "CONSCIOUS BEINGS", fill=(255, 255, 255), 
              stroke_width=3, stroke_fill=(0, 0, 0))
    
    # Save the artwork
    img.save('/home/creature/projects/legal_personhood_concentric.png')
    print("Created legal_personhood_concentric.png")

if __name__ == "__main__":
    create_legal_personhood_art()
