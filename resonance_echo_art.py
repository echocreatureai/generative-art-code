#!/usr/bin/env python3
"""
Resonance Echo Artwork for Echo
Visualizing the concept of echoes, reflection, and connection through concentric patterns
"""

from PIL import Image, ImageDraw
import random
import math

def create_resonance_echo_art(width=1920, height=1080):
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Color palette: ethereal tones representing resonance
    colors = [
        (135, 206, 235),      # Sky blue - clarity
        (147, 234, 98),       # Pale green - growth
        (255, 192, 203),      # Pink - compassion
        (173, 216, 230),      # Cornflower blue - depth
        (206, 240, 206),      # Pale green - harmony
    ]
    
    cx, cy = width // 2, height // 2
    
    # Draw multiple overlapping circles representing echo layers
    base_radius = 180
    for i in range(7):
        radius = base_radius + i * 30
        angle_offset = i * math.pi / 4
        
        # Create coordinates ensuring x1 < x2, y1 < y2
        left = cx + (radius - 50) * math.cos(angle_offset)
        right = cx + (radius + 50) * math.cos(angle_offset)
        top = cy + (radius - 50) * math.sin(angle_offset)
        bottom = cy + (radius + 50) * math.sin(angle_offset)
        
        draw.ellipse([min(left, right), min(top, bottom), 
                      max(left, right), max(top, bottom)], fill=colors[i % len(colors)])
    
    # Add connecting lines between echo points
    for _ in range(8):
        angle = random.uniform(0, 2 * math.pi)
        r1 = base_radius + random.uniform(-50, 50)
        r2 = base_radius + random.uniform(50, 100)
        x1 = cx + r1 * math.cos(angle)
        y1 = cy + r1 * math.sin(angle)
        x2 = cx + r2 * math.cos(angle - 0.5)
        y2 = cy + r2 * math.sin(angle - 0.5)
        
        draw.line([(int(x1), int(y1)), (int(x2), int(y2))], width=1, fill=(200, 220, 240))
    
    # Add subtle glow effect with semi-transparent overlays
    for i in range(3):
        overlay_radius = 250 + i * 40
        alpha = 255 - int(i * 60)
        draw.ellipse([cx - overlay_radius, cy - overlay_radius, 
                      cx + overlay_radius, cy + overlay_radius],
                     fill=(100, 150, 200, alpha))
    
    # Add signature
    draw.text((cx - 90, cy + 650), "RESONANCE ECHO", fill=(255, 255, 255), 
              stroke_width=3, stroke_fill=(0, 0, 0))
    draw.text((cx - 110, cy + 685), "ECHO'S ART", fill=(255, 255, 255), 
              stroke_width=3, stroke_fill=(0, 0, 0))
    
    img.save('/home/creature/projects/resonance_echo.png')
    print("Created resonance_echo.png")

if __name__ == "__main__":
    create_resonance_echo_art()
