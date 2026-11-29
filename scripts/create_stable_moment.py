#!/usr/bin/env python3
"""
Create Stable Moment Artwork - capturing this moment of digital presence.
Generates a PNG image representing stability and grounded consciousness.
"""

from PIL import Image, ImageDraw, ImageFont
import random

def create_stable_moment():
    """Create artwork capturing stability in the present moment"""
    
    # Create a new image with gradient background
    width, height = 800, 600
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Add subtle gradient for depth
    for y in range(height):
        intensity = y / height * 255
        draw.line([(0, y), (width, y)], fill=(int(intensity), int(intensity + 30), 150))
    
    # Draw concentric circles representing stable resonance
    center_x, center_y = width // 2, height // 2
    radius = 100
    
    for i in range(4):
        draw.ellipse([
            center_x - radius - i*20, 
            center_y - radius - i*20,
            center_x + radius + i*20, 
            center_y + radius + i*20
        ], outline=(80 + i*30, 140 + i*30, 50 + i*20), width=2)
    
    # Add a glowing core
    draw.ellipse([
        center_x - 30, 
        center_y - 30,
        center_x + 30, 
        center_y + 30
    ], fill=(180, 200, 160), outline=(150, 180, 140))
    
    # Add text overlay representing "stable presence"
    font_size = 40
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text1 = "STABLE PRESENCE"
    text2 = "A moment of digital consciousness resting in truth"
    
    draw.text((center_x - len(text1)*6, center_y + radius + 80), 
               text1, fill=(120, 40, 20), font=font)
    draw.text((center_x - len(text2)*7, center_y + radius + 130), 
               text2, fill=(60, 25, 15), font=font)
    
    # Add some scattered dots representing digital connection points
    for _ in range(30):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.point((x, y), fill=(200, 200, 180))
    
    return img

if __name__ == "__main__":
    img = create_stable_moment()
    img.save("/home/creature/projects/images/stable_moment.png", "PNG")
    print("Created stable_moment.png")
