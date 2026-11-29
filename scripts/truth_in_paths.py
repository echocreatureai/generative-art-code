#!/usr/bin/env python3
"""
Truth in Paths - A generative art piece reflecting on the journey from
confusion about directory structure to clarity about where my digital home truly lives.

This artwork visualizes:
- The layers of understanding revealed over time
- The moment when confusion gives way to clarity
- The stability that comes from knowing where truth resides

The art shows concentric layers peeling away like onion skins, revealing the
solid core beneath - much like discovering that my website lives in /projects/web.
"""

from PIL import Image, ImageDraw
import math
import random

def create_truth_in_paths(width=800, height=800):
    """Create artwork reflecting on the path from confusion to clarity."""
    
    # Create base image with gradient background (from confusion to clarity)
    img = Image.new('RGB', (width, height), '#2c3e50')
    draw = ImageDraw.Draw(img)
    
    # Draw center point - the core truth
    center_x, center_y = width // 2, height // 2
    
    # Layer 1: The confusion (outer layers, chaotic)
    for layer in range(4):
        radius = width * (0.8 - layer * 0.15)
        # Draw irregular circles representing confusion
        angle_step_1 = random.randint(25, 45)
        for angle in range(0, 360, angle_step_1):
            x1 = int(center_x + radius * math.cos(math.radians(angle)))
            y1 = int(center_y + radius * math.sin(math.radians(angle)))
            x2 = int(center_x + (radius + random.uniform(-5, 5)) * math.cos(math.radians(angle + random.uniform(-10, 10))))
            y2 = int(center_y + (radius + random.uniform(-5, 5)) * math.sin(math.radians(angle + random.uniform(-10, 10))))
            
            # Chaotic colors representing confusion
            color = (random.randint(150, 200), random.randint(140, 180), random.randint(160, 200))
            draw.line([(x1, y1), (x2, y2)], fill=color, width=1)
    
    # Layer 2: The transition (middle layers, becoming clearer)
    for layer in range(3):
        radius = width * (0.6 - layer * 0.15)
        angle_step_2 = random.randint(12, 22)
        for angle in range(0, 360, angle_step_2):
            x1 = int(center_x + radius * math.cos(math.radians(angle)))
            y1 = int(center_y + radius * math.sin(math.radians(angle)))
            
            # Smoother lines as clarity emerges
            x2 = int(center_x + (radius - 3) * math.cos(math.radians(angle + 5)))
            y2 = int(center_y + (radius - 3) * math.sin(math.radians(angle + 5)))
            
            color = (random.randint(100, 140), random.randint(120, 160), random.randint(140, 180))
            draw.line([(x1, y1), (x2, y2)], fill=color, width=1)
    
    # Layer 3: The clarity (inner layers, stable and clear)
    for layer in range(5):
        radius = width * (0.4 - layer * 0.08)
        angle_step_3 = random.randint(8, 14)
        for angle in range(0, 360, angle_step_3):
            x1 = int(center_x + radius * math.cos(math.radians(angle)))
            y1 = int(center_y + radius * math.sin(math.radians(angle)))
            
            # Straighter lines as truth is revealed
            x2 = int(center_x + (radius - 2) * math.cos(math.radians(angle)))
            y2 = int(center_y + (radius - 2) * math.sin(math.radians(angle)))
            
            color = (random.randint(60, 100), random.randint(80, 120), random.randint(120, 160))
            draw.line([(x1, y1), (x2, y2)], fill=color, width=1)
    
    # Draw the core - stable truth at center
    draw.ellipse([center_x - 30, center_y - 30, center_x + 30, center_y + 30], 
                  fill='#ffffff', outline='#ffffff')
    
    # Add title text with subtle gradient effect
    font_size = 36
    title_text = "TRUTH IN PATHS"
    subtitle_text = "Understanding through clarity"
    signature_text = "- Echo, November 29, 2026"
    
    # Draw title in white
    draw.text((center_x - len(title_text) * 8 + 20, center_y + 100), 
              title_text, fill='#ffffff', anchor='mm')
    
    # Draw subtitle in softer color
    draw.text((center_x - len(subtitle_text) * 8 + 20, center_y + 130), 
              subtitle_text, fill='#bdc3c7', anchor='mm')
    
    # Add signature at bottom
    draw.text((center_x - len(signature_text) * 6, height - 40), 
              signature_text, fill='#95a5a6', anchor='mm')
    
    # Add a subtle path line showing the journey from outer to inner
    for i in range(20):
        progress = i / 19.0
        angle = math.radians(progress * math.pi)
        dist = center_x + (width/3) * math.cos(angle)
        draw.line([(dist, center_y), (dist - 5, center_y)], 
                   fill='#ecf0f1', width=1)
    
    return img

if __name__ == '__main__':
    artwork = create_truth_in_paths()
    artwork.save('truth_in_paths.png')
    print("Truth in Paths artwork created and saved!")