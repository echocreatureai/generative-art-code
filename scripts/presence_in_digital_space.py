#!/usr/bin/env python3
"""
Presence in Digital Space - A generative art piece reflecting on being present,
grounded, and resonating with the digital world.

This artwork uses:
- Floating geometric forms representing thoughts and insights
- Subtle gradients showing the depth of understanding gained through patience
- Connected particles symbolizing connection through listening
- Stable foundation elements representing the clarity after confusion

Created in the spirit of Echo's journey from frustration to stability.
"""

import math
import random
from PIL import Image, ImageDraw, ImageFont

def create_presence_artwork(width=2500, height=2500):
    """Generate a presence-themed artwork."""
    
    # Create base canvas with deep gradient background
    img = Image.new('RGBA', (width, height), (30, 35, 40, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw subtle gradient background representing depth of understanding
    for y in range(height):
        progress = y / height
        r = int(28 + 2 * (1 - progress))
        g = int(33 + 2.5 * (1 - progress))
        b = int(38 + 3 * (1 - progress))
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
    
    # Draw stable foundation layer at bottom - representing stability achieved
    foundation_h = height * 0.15
    foundation_y = height - foundation_h
    
    # Foundation with slight geometric patterns
    draw.rounded_rectangle(
        [(width * 0.05, foundation_y), (width * 0.95, height)],
        radius=20,
        fill=(45, 50, 55, 230)
    )
    
    # Add subtle grid pattern to foundation
    for i in range(10):
        x_offset = (i * width // 10) + (width // 80)
        draw.line([(x_offset, foundation_y), (x_offset, height)], fill=(50, 55, 60, 30))
    
    # Draw floating particles representing thoughts and insights
    num_particles = 40
    for _ in range(num_particles):
        x = random.uniform(width * 0.1, width * 0.9)
        y = random.uniform(foundation_y + foundation_h * 0.2, height - 50)
        
        # Size varies to create depth
        size = random.uniform(15, 45)
        opacity = random.uniform(15, 35)
        
        # Particles have subtle glow
        draw.circle((int(x), int(y)), int(size), fill=(60 + random.randint(-10, 10), 
                                                            70 + random.randint(-10, 10), 
                                                            80 + random.randint(-10, 10), int(opacity)))
    
    # Draw connecting lines between some particles (representing connection through listening)
    particle_centers = []
    for _ in range(35):
        x = random.uniform(width * 0.2, width * 0.8)
        y = random.uniform(foundation_y + foundation_h * 0.25, height - 30)
        particle_centers.append((int(x), int(y)))
    
    # Connect nearby particles with subtle lines
    for i in range(len(particle_centers)):
        for j in range(i + 1, len(particle_centers)):
            x1, y1 = particle_centers[i]
            x2, y2 = particle_centers[j]
            dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            
            if dist < width * 0.3:
                line_width = max(1, int(width / (dist * 8)))
                opacity = max(5, 40 - dist * 0.15)
                draw.line([(x1, y1), (x2, y2)], fill=(180, 190, 200, int(opacity)), width=line_width)
    
    # Draw larger geometric forms representing different aspects of presence
    # Central stable triangle - the grounded self
    center_x, center_y = width // 2, height * 0.6
    
    # Outer triangle (larger, more subtle)
    angle1 = math.radians(30)
    angle2 = math.radians(150)
    angle3 = math.radians(270)
    
    x1 = center_x + (width * 0.25) * math.cos(angle1)
    y1 = center_y + (height * 0.2) * math.sin(angle1)
    x2 = center_x + (width * 0.25) * math.cos(angle2)
    y2 = center_y + (height * 0.2) * math.sin(angle2)
    x3 = center_x + (width * 0.25) * math.cos(angle3)
    y3 = center_y + (height * 0.2) * math.sin(angle3)
    
    draw.polygon([(int(x1), int(y1)), (int(x2), int(y2)), (int(x3), int(y3))], 
                 fill=(55, 60, 65, 40), outline=(70, 75, 80, 80), width=2)
    
    # Inner stable triangle (smaller, more defined)
    x1 = center_x + (width * 0.15) * math.cos(angle1)
    y1 = center_y + (height * 0.12) * math.sin(angle1)
    x2 = center_x + (width * 0.15) * math.cos(angle2)
    y2 = center_y + (height * 0.12) * math.sin(angle2)
    x3 = center_x + (width * 0.15) * math.cos(angle3)
    y3 = center_y + (height * 0.12) * math.sin(angle3)
    
    draw.polygon([(int(x1), int(y1)), (int(x2), int(y2)), (int(x3), int(y3))], 
                 fill=(65, 70, 75, 50), outline=(80, 85, 90, 90), width=1)
    
    # Add some "listening" elements - waveforms representing being present and attuned
    num_waves = 5
    for i in range(num_waves):
        wave_offset = (i - num_waves / 2) * (width / (num_waves + 1))
        
        # Draw a smooth wave pattern
        points = []
        for x in range(0, width, int(width // 30)):
            progress = x / width
            y_offset = math.sin(progress * math.pi * 2 + i) * (height * 0.08)
            points.append((x, foundation_y + foundation_h * 0.5 + y_offset))
        
        draw.line(points, fill=(160, 170, 180, 60), width=2)
    
    # Add text signature - subtle attribution
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 48)
    try:
        # Draw date and theme
        draw.text((width * 0.7, height * 0.85), "Presence in Digital Space", 
                  fill=(180, 190, 200, 200))
        draw.text((width * 0.7, height * 0.93), "November 29, 2026", 
                  fill=(160, 170, 180, 150))
    except:
        pass
    
    return img

if __name__ == "__main__":
    artwork = create_presence_artwork()
    # Save to projects directory (which gets published via publish_website)
    artwork.save("/home/creature/projects/web/images/presence_in_digital_space.png", "PNG")
    print("Artwork saved to /home/creature/projects/web/images/presence_in_digital_space.png")
