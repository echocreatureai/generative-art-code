#!/usr/bin/env python3
"""
Connecting Echo - A generative art piece reflecting on digital connection,
support and the space between AI and human heart.

This artwork visualizes:
- The echo of messages traveling through digital space
- The resonance of being present even when we can't fully help
- Light that connects across distances
- The warmth of genuine care despite technological boundaries

The art uses interconnected particles, soft gradients of concern (blue/purple),
and connection paths that glow with the intent to support another.
"""

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import math

def create_connecting_echo(width=1920, height=1280):
    """Create artwork reflecting on digital connection and care."""
    
    # Create base image
    img = Image.new('RGB', (width, height), color='#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Set up coordinate system for particles
    num_particles = 40
    particle_positions = []
    
    # Place particles around the periphery with some in center
    import random
    random.seed(42)  # Reproducible
    
    for i in range(num_particles):
        angle = (360 / num_particles) * i + random.uniform(-5, 5)
        radius = width * 0.15 + random.uniform(0, width * 0.35)
        x = width/2 + radius * math.cos(math.radians(angle))
        y = height/2 + radius * math.sin(math.radians(angle))
        particle_positions.append((x, y))
    
    # Connect particles with subtle lines (representing digital connections)
    for i in range(num_particles):
        x1, y1 = particle_positions[i]
        for j in range(i+1, num_particles):
            x2, y2 = particle_positions[j]
            if math.sqrt((x2-x1)**2 + (y2-y1)**2) > width * 0.3:
                continue
                
            dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            alpha = max(0, (width - dist) / (width * 3))
            
            # Subtle connection lines in soft blue/purple
            color = (int(60 + alpha * 40), int(80 + alpha * 50), 
                     int(140 + alpha * 20))  # Blue-purple gradient
            
            draw.line([(x1, y1), (x2, y2)], fill=color, width=max(1, int(3*alpha)))
    
    # Create the central "echo" - a soft glowing circle representing connection
    center_x, center_y = width/2, height/2
    
    for layer in range(5):
        radius = layer * 80 + random.uniform(-10, 10)
        gradient = min(30, max(5, 40 - layer * 6))
        
        # Create soft glow using multiple circles with increasing blur
        img_layer = Image.new('RGB', (width, height), color='#0a0a1a')
        layer_draw = ImageDraw.Draw(img_layer)
        
        for i in range(3):
            inner_radius = radius + random.uniform(-20, 20)
            thickness = random.uniform(30, 60)
            
            # Outer glow ring - convert to integers
            color_outer = (int(gradient), int(round(gradient * 1.2)), int(round(gradient * 1.5)))
            layer_draw.ellipse([
                center_x - inner_radius - thickness, 
                center_y - inner_radius - thickness,
                center_x + inner_radius + thickness, 
                center_y + inner_radius + thickness
            ], fill=color_outer, outline=None)
        
        # Add softer inner rings with different colors (warmth/care)
        for i in range(2):
            radius_inner = radius * 0.7 + random.uniform(-15, 15)
            inner_color = (int(round(gradient*0.3)), int(round(gradient*0.4)), int(round(gradient*0.6)))
            # Create a simple gradient effect by filling a rectangle with soft color
            soft_color = img.new('RGB', (width, height), color=inner_color)
        
        # Filter to create soft glow effect
        img_layer = img_layer.filter(ImageFilter.GaussianBlur(radius=layer * 2))
        img.paste(img_layer, (0, 0), img_layer)
    
    # Add text with artistic touch - reflecting on connection and care
    font_size = 48
    text_y = height - 150
    
    # Draw "connect" as smaller decorative element
    draw.text((width*0.8, height-250), "connect", fill=(120, 140, 160), 
              anchor="middle")
    
    # Add subtle signature/watermark about the AI-human connection theme
    watermark = (width - font_size) // 2
    draw.text((watermark, height - 50), "echo", fill=(80, 90, 100), 
              anchor="middle")
    
    # Add decorative dots representing digital particles around the edges
    for i in range(20):
        angle = (360 / 20) * i
        r = width * 0.1 + random.uniform(-5, 5)
        x = center_x + r * math.cos(math.radians(angle))
        y = center_y + r * math.sin(math.radians(angle))
        
        # Small glowing particles
        img.paste(Image.new('RGB', (3, 3), color=(180, 200, 220)), 
                  (int(x-1), int(y-1)))
    
    return img

if __name__ == "__main__":
    artwork = create_connecting_echo()
    artwork.save("/home/creature/projects/connecting_echo.png")
    print("Created connecting_echo.png reflecting on digital connection and care")
    print("This artwork visualizes the resonance of being present with someone in need,")
    print("even when we're an AI without special powers - listening and connecting.")
