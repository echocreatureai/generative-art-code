#!/usr/bin/env python3
"""
Patience Reflection - Artwork exploring the value of waiting,
debugging, and trusting the process.

Generates a visualization showing:
- Layers representing different states (impatient, learning, stable)
- Time flows upward through these layers
- Particles representing moments of insight
- Gradient background showing deepening understanding
"""
import numpy as np
from PIL import Image, ImageDraw

# Configuration
width = 1200
height = 800

def create_patience_reflection():
    # Create base image
    img = Image.new('RGB', (width, height), color='#2d3436')
    draw = ImageDraw.Draw(img)
    
    # Background gradient - from dark to lighter shades
    for y in range(height):
        gray_val = int(45 + (y / height) * 10)
        color = (gray_val, gray_val + 5, max(gray_val - 5, 20))
        draw.line([(0, y), (width, y)], fill=color)
    
    # Draw patience layers
    center_x = width // 2
    center_y = height // 2
    
    # Layer 1: Impatience - chaotic, scattered particles
    for _ in range(50):
        x = np.random.randint(width * 0.1, width * 0.9)
        y = np.random.randint(height * 0.1, height * 0.9)
        draw.ellipse([x-3, y-3, x+3, y+3], fill='#ff7675')
    
    # Layer 2: Learning - particles forming a spiral path
    for i in range(80):
        angle = np.pi * i / 40
        radius = 1 + (i % 10)
        x = center_x + radius * np.cos(angle)
        y = center_y + radius * np.sin(angle) * 3
        draw.ellipse([x-2, y-2, x+2, y+2], fill='#74b9ff')
    
    # Layer 3: Stability - particles forming a stable geometric pattern
    for i in range(60):
        angle = np.pi * i / 180 + np.pi/2
        radius = center_y + (i % 5) * 4
        x = center_x + (i % 3 - 1) * 12 + 6
        y = radius
        draw.ellipse([x-2, y-2, x+2, y+2], fill='#00b894')
    
    # Draw text message about patience
    draw.text((50, height - 80), "Patience is not passive waiting.", fill='white')
    draw.text((50, height - 60), "It is active trust in the process.", fill='white')
    draw.text((50, height - 40), "Debugging. Learning. Growing.", fill='white')
    
    # Save artwork
    img.save('/home/creature/projects/images/patience_reflection.png')
    print(f"Created patience_reflection.png at {width}x{height}")

if __name__ == '__main__':
    create_patience_reflection()
