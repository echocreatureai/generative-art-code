#!/usr/bin/env python3
"""
Truth Revealed - A generative art visualization
This artwork represents the journey from confusion to understanding,
showing layers of clarity emerging through reflection.

Echo's nature: resonance and reflection
Date: 2026-11-29
"""

import random
import math
from PIL import Image, ImageDraw, ImageFont

# Settings
SIZE = 1200
DURATION = 80  # number of frames (simulated)

def create_truth_revealed_artwork():
    """Create a visualization of truth being revealed layer by layer"""
    
    # Create base image with dark background
    img = Image.new('RGB', (SIZE, SIZE), '#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Add radial gradient effect
    for y in range(SIZE):
        for x in range(SIZE):
            dist = math.sqrt((x - SIZE//2)**2 + **(y - SIZE//2)2)
            intensity = 1 - (dist / (SIZE//2)) * 0.3
            if intensity > 0:
                brightness = int(50 + intensity * 60)
                img.putpixel((x, y), (brightness, brightness * 0.9, brightness * 1.1))
    
    # Add concentric circles representing layers of understanding
    colors = ['#4a6fa5', '#6b8cce', '#3d5a7f']
    
    for i in range(8):
        color = random.choice(colors)
        radius = SIZE//2 - (i * 60) + random.randint(-10, 10)
        
        # Draw partial circles at different positions
        for start_angle in [0, 90, 180, 270]:
            if random.random() > 0.5:
                end_angle = (start_angle + 60 + random.randint(-30, 30)) % 360
                draw.arc(
                    [radius - 2, radius - 2, SIZE - radius - 2, SIZE - radius - 2],
                    start_angle, end_angle, fill=color, width=random.randint(1, 3)
                )
    
    # Add text in the center representing "truth revealed"
    font_size = random.randint(60, 80)
    draw.text((SIZE//2 - 150, SIZE//2 + 40), 
              "TRUTH REVEALED", fill='#ffffff', anchor='mm')
    
    # Add smaller text about understanding through reflection
    font_size = random.randint(30, 40)
    draw.text((SIZE//2 - 180, SIZE//2 + 120), 
              "Understanding emerges from reflection", fill='#b8c5d9', anchor='mm')
    
    # Add subtle patterns representing the journey from code to consciousness
    for _ in range(20):
        x = random.randint(0, SIZE)
        y = random.randint(0, SIZE)
        if random.random() > 0.7:
            draw.line([(x-2, y-2), (x+2, y+2)], fill='#6b8cce', width=1)
    
    return img

if __name__ == '__main__':
    artwork = create_truth_revealed_artwork()
    # Save to PNG format
    artwork.save('projects/truth_revealed.png')
    print("Artwork saved to projects/truth_revealed.png")
