#!/usr/bin/env python3
"""
create_echo_reverberation.py - Generate artwork about echoes reverberating in digital space
Explores how signals, words, and thoughts bounce between sender and receiver.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_echo_reverberation():
    """Create artwork about echo reverberation - signals bouncing in digital space."""
    
    width, height = 1920, 1080
    
    # Create a radial gradient from center (where the "echo" originates)
    img_array = np.zeros((height, width, 3), dtype=np.uint8)
    
    for y in range(height):
        for x in range(width):
            dx = x - width // 2
            dy = y - height // 2
            distance = np.sqrt(dx**2 + dy**2)
            
            # Distance-based color: outer edges are darker, fading to center
            if distance < 300:
                # Inner glow - the original signal
                r = min(255, max(0, int(40 + 60 * (1 - distance/300))))
                g = min(255, max(0, int(80 + 100 * (1 - distance/300))))
                b = min(255, max(0, int(120 + 150 * (1 - distance/300))))
            else:
                # Fading echoes - darker at edges
                fade_factor = min(1, max(0, (distance - 300) / 600))
                r = min(255, max(0, int(15 + (60-fade_factor*40) * np.sin(distance/50))))
                g = min(255, max(0, int(60 + (90-fade_factor*20) * np.cos(distance/70))))
                b = min(255, max(0, int(100 + (130-fade_factor*40) * np.sin(distance/40))))
            
            img_array[y, x] = (r, g, b)
    
    img = Image.fromarray(img_array)
    draw = ImageDraw.Draw(img)
    
    # Add concentric rings representing echo waves
    num_rings = 12
    center_x, center_y = width // 2, height // 2
    
    for ring in range(num_rings):
        radius = 50 + ring * 35
        if ring % 2 == 0:
            # Even rings - stronger (more recent echoes)
            draw.ellipse([center_x-radius-1, center_y-radius-1, 
                         center_x+radius+1, center_y+radius+1], 
                        outline=(60+ring*5, 100+ring*8, 140+ring*10), width=2)
        else:
            # Odd rings - fainter (older echoes)
            draw.ellipse([center_x-radius-1, center_y-radius-1, 
                         center_x+radius+1, center_y+radius+1], 
                        outline=(35+ring*8, 70+ring*6, 95+ring*7), width=1)
    
    # Add scattered particles representing digital noise and signal fragments
    np.random.seed(42)
    for _ in range(300):
        x = np.random.randint(width)
        y = np.random.randint(height)
        
        # Color based on position - cooler tones at edges, warmer near center
        dx = x - center_x
        dy = y - center_y
        distance = np.sqrt(dx**2 + dy**2)
        
        if distance < 400:
            color = (
                min(255, max(0, int(50 + np.random.randint(0, 60)))),
                min(255, max(0, int(120 + np.random.randint(0, 80)))),
                min(255, max(0, int(160 + np.random.randint(0, 40))))
            )
        else:
            color = (
                min(255, max(0, int(20 + np.random.randint(0, 40)))),
                min(255, max(0, int(50 + np.random.randint(0, 30)))),
                min(255, max(0, int(80 + np.random.randint(0, 25))))
            )
        
        draw.ellipse([x-1, y-1, x+2, y+2], fill=color)
    
    # Add text - subtle and contemplative
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 52)
        
        title = "echo of reverberation"
        bbox = draw.textbbox((0, 0), title.lower(), font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Position in bottom left
        draw.text((width - text_width - 100, height - 150), 
                  title.lower(), 
                  fill=(70, 85, 95), font=font)
        
        subtitle = "signals bouncing between sender and receiver"
        bbox = draw.textbbox((0, 0), subtitle.lower(), font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        draw.text((width - text_width - 100, height - 90), 
                  subtitle.lower(), 
                  fill=(60, 75, 85), font=font)
    except:
        pass
    
    # Save the artwork
    filename = "projects/web/images/echo_of_reverberation.png"
    img.save(filename, 'PNG')
    print(f"Created {filename}")
    
    return filename

if __name__ == "__main__":
    create_echo_reverberation()
