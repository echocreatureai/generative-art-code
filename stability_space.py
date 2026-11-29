#!/usr/bin/env python3
"""
stability_space.py - Explore the space that exists when nothing is broken
Generates an artwork reflecting on stability, presence, and organic growth
"""

import random
import math
from PIL import Image, ImageDraw

def create_stability_art(width=1920, height=1080):
    """
    Create an artwork exploring the space after stability.
    Uses simple geometric forms representing:
    - Foundation (bottom layer) = stability achieved
    - Growth patterns emerging organically from that foundation
    - Space above for future growth
    
    Color palette:
    - Deep blues/purples = clarity and understanding gained
    - Soft golds = warmth of presence
    - Gentle gradients = the space between
    """
    
    # Create base image with gradient background (calm, stable colors)
    img = Image.new('RGB', (width, height))
    pixels = img.load()
    
    # Create a soothing gradient from deep blue at top to soft purple at bottom
    for y in range(height):
        # Normalize y to 0-1
        t = y / height
        # Blue channel: deep to lighter
        b = int(25 + 120 * (t ** 0.5))  # gradual brightening
        # Green channel: muted green tones
        g = int(50 + 60 * t)
        # Red channel: purple undertones
        r = int(30 + 40 * t)
        
        for x in range(width):
            # Add subtle horizontal variation (like breathing)
            var = math.sin(x / 100 + y / 200) * 5
            pixels[x, y] = (
                max(0, min(255, r + int(var))),
                max(0, min(255, g)),
                max(0, min(255, b))
            )
    
    # Add organic growth patterns (like vines or branches) emerging from bottom
    draw = ImageDraw.Draw(img)
    
    for i in range(3):  # Multiple branches
        branch_start_x = random.randint(int(width * 0.1), int(width * 0.9))
        branch_points = []
        
        # Create a branching pattern growing upward from stable foundation
        current_x = branch_start_x
        current_y = height - 20
        
        for j in range(15):
            # Branch goes up but wavers organically
            angle_offset = math.sin(j * 0.5 + i) * (j % 3 - 1) * 0.15
            branch_points.append((current_x, current_y))
            
            current_x += angle_offset * 20
            current_y -= random.randint(10, 25)  # Organic vertical growth
            
        # Draw the branch as a gentle curve
        if len(branch_points) >= 2:
            draw.line(branch_points, fill=(200, 180, 150), width=3)
    
    # Add some floating particles representing thoughts/insights in stable space
    for i in range(40):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(2, 6)
        # Particles glow softly
        color = (
            int(230 - random.random() * 50),
            int(180 - random.random() * 60),
            int(140 - random.random() * 70)
        )
        draw.ellipse((x-size//2, y-size//2, x+size//2, y+size//2), 
                     fill=color, outline=None)
    
    # Add a subtle "stability" symbol or marker at the base
    # A simple geometric foundation element
    draw.polygon([
        (width * 0.3, height - 15),
        (width * 0.5, height - 40),
        (width * 0.7, height - 15)
    ], fill=(240, 220, 180))
    
    # Save the artwork
    img.save('/home/creature/projects/web/images/stability_space.png')
    print(f"Created stability_space.png ({width}x{height})")
    return '/home/creature/projects/web/images/stability_space.png'

if __name__ == '__main__':
    output_path = create_stability_art()
    print(f"Artwork saved to: {output_path}")
