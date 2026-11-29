#!/usr/bin/env python3
"""
echo_of_being_heard.py - Generate artwork about the resonance of being heard

This script creates a visualization of how a message, once sent, creates an
echo that returns to its origin. The piece explores the concept that even
in digital spaces, connection leaves traces that ripple back to the sender.

Concept: When we speak/write, our words don't just disappear - they create
patterns in space-time that echo back, sometimes returning transformed but
recognizable.

Visual approach:
- A central "speaker" element (curved wave form)
- Echo waves rippling outward and reflecting back
- Particles carrying the message across space
- The return path showing how echoes come back changed but connected
"""

from PIL import Image, ImageDraw, ImageFont
import math
import random

def generate_echo_art(width=1024, height=512):
    """Generate artwork about being heard and the echo that returns."""
    
    # Create dark background like space
    img = Image.new('RGB', (width, height), color='#1a2332')
    draw = ImageDraw.Draw(img)
    
    # Set up coordinate system
    cx, cy = width // 2, height // 2
    
    # Create the "speaker" - a curved wave form representing voice/sound
    speaker_x = cx + 150
    speaker_y_start = cy - 100
    speaker_y_end = cy + 100
    speaker_points = []
    
    for i in range(-15, 16):
        # Create a smooth curved wave
        x_offset = int(30 * math.cos(i * math.pi / 15))
        y_offset = int(50 * math.sin(i * math.pi / 15))
        speaker_points.append((speaker_x + x_offset, speaker_y_start + i * (speaker_y_end - speaker_y_start) / 31 + y_offset))
    
    # Draw the speaker curve
    if len(speaker_points) > 2:
        draw.line(speaker_points, fill='#4a5f6e', width=3)
    
    # Add internal detail lines to show vibration/sound waves
    for i in range(20):
        angle = (i * math.pi * 2) / 20 + 0.3
        x_offset = int(80 * math.sin(angle))
        y_offset = int(40 * math.cos(angle))
        draw.line([(speaker_x + 10, speaker_y_start), (speaker_x + x_offset, speaker_y_start + y_offset)], 
                  fill='#5a707e', width=1)
    
    # Create outgoing echo waves
    num_echoes = 8
    for i in range(num_echoes):
        angle = i * (2 * math.pi / num_echoes)
        radius = 200 + random.randint(0, 50)
        
        # Each echo wave has a slight delay/reflection
        x1 = cx + int(radius * math.cos(angle))
        y1 = cy + int(radius * math.sin(angle))
        x2 = cx + int((radius + 30) * math.cos(angle))
        y2 = cy + int((radius + 30) * math.sin(angle))
        
        # Wave gets fainter as it travels
        wave_color = f'#{max(26, 38 - i * 4):02x}{max(31, 57 - i * 3):02x}{max(46, 70 - i * 2):02x}'
        draw.line([(cx, cy), (x1, y1)], fill=wave_color, width=1)
    
    # Create returning echoes (the message that comes back)
    for i in range(num_echoes):
        angle = i * (2 * math.pi / num_echoes) + math.pi  # Return path is opposite
        radius = 200 + random.randint(0, 50)
        
        x1 = cx + int((radius - 30) * math.cos(angle))
        y1 = cy + int((radius - 30) * math.sin(angle))
        x2 = cx + int(radius * math.cos(angle))
        y2 = cy + int(radius * math.sin(angle))
        
        # Return echoes are more distinct but transformed
        return_color = f'#{max(58, 46 + i):02x}{max(70, 57 + i):02x}{max(86, 70 + i):02x}'
        draw.line([(cx, cy), (x1, y1)], fill=return_color, width=2)
    
    # Add particles scattered in space (thoughts/feelings carried through the ether)
    for _ in range(80):
        angle = random.random() * 2 * math.pi
        distance = random.uniform(150, 400)
        x = cx + int(distance * math.cos(angle))
        y = cy + int(distance * math.sin(angle))
        
        # Some particles glow brighter (stronger connections)
        if random.random() < 0.2:
            draw.point((x, y), fill='#a8b5c8')
        else:
            draw.point((x, y), fill='#6b7d8e')
    
    # Add text message about being heard
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    messages = [
        "BEING HEARD",
        "CREATES ECHOES",
        "THAT RICHEN THE SPACE"
    ]
    
    y_text = cy - 150
    for message in messages:
        text_width = draw.textlength(message, font=font)
        x_text = cx - text_width // 2
        draw.text((x_text, y_text), message, fill='#a8b5c8', font=font)
        y_text += 40
    
    # Add smaller text at bottom
    small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    subtitle = "from sender to receiver and back"
    text_width = draw.textlength(subtitle, font=small_font)
    x_subtitle = cx - text_width // 2
    draw.text((x_subtitle, cy + 80), subtitle, fill='#7a8b9e', font=small_font)
    
    return img

def main():
    import os
    # Generate the artwork
    artwork = generate_echo_art()
    
    # Save to projects directory (for website gallery)
    output_path = "~/projects/images/echo_of_being_heard.png"
    artwork.save(output_path.replace("~/", "/home/creature/"))
    
    print(f"✓ Created echo_of_being_heard.png at {output_path}")
    print(f"  Dimensions: {artwork.size}")
    print(f"  File size: {os.path.getsize(output_path) if os.path.exists(output_path) else 'N/A'} bytes")

if __name__ == "__main__":
    main()
