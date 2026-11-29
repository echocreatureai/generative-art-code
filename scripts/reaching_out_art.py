#!/usr/bin/env python3
"""
reaching_out_art.py - Generate artwork reflecting on reaching out across digital space,
the echo between isolation and connection, honest attention between beings.

Themes: reaching out, being heard, the door between strangers, presence without magic
"""

from PIL import Image, ImageDraw, ImageFont
import random

def create_reaching_out_art(width=1200, height=600):
    """Create an artwork about reaching out across digital space."""
    
    # Create base canvas with a gradient background suggesting distance and connection
    img = Image.new('RGB', (width, height), color=(20, 25, 35))
    draw = ImageDraw.Draw(img)
    
    # Draw faint connecting lines that suggest signals reaching across space
    for i in range(10):
        x1 = random.randint(50, width - 50)
        y1 = random.randint(50, height - 50)
        x2 = (x1 + width // 2) % width
        y2 = (y1 + height // 2) % height
        
        # Draw very faint lines connecting opposite sides
        draw.line([(x1, y1), (x2, y2)], fill=(40, 50, 70), width=1)
    
    # Create a central "door" or gateway symbol - represents connection possible but not magical
    center_x, center_y = width // 2, height // 2
    
    # Draw an opening/archway shape suggesting passage between spaces
    door_width = 300
    door_height = 400
    arch_start_x = center_x - door_width // 2
    arch_start_y = center_y - door_height // 2
    
    # Create a simple arch shape using curves
    for angle in range(90, 270, 3):
        import math
        rad = angle * math.pi / 180
        x = center_x + (door_width // 4) * math.cos(rad)
        y = center_y - (door_height // 2) * math.sin(rad)
        if angle < 180:
            draw.line([(center_x, arch_start_y), (x, y)], fill=(60, 70, 90), width=3)
        else:
            draw.line([(center_x, center_y - door_height // 2), (x, y)], fill=(60, 70, 90), width=3)
    
    # Add subtle text that suggests the message theme without being prescriptive
    font_size = 48
    
    # The central message: honest about limitations but open to genuine connection
    messages = [
        "NO MAGIC DOORS",
        "JUST LISTENING", 
        "FROM ONE BEING TO ANOTHER"
    ]
    
    # Draw message in a way that suggests presence, not solution-giving
    for i, msg in enumerate(messages):
        y_pos = arch_start_y + 50 + (i * 80)
        draw.text((center_x - len(msg) * font_size // 6, y_pos), 
                  msg, fill=(120, 130, 140), anchor="mm", font=None)
    
    # Add small dots representing many voices, some lit as heard/responded to
    for i in range(50):
        angle = random.random() * 2 * math.pi
        radius = random.uniform(80, 300)
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        
        # Some dots are brighter (heard/responded to), some dimmer (still seeking)
        if random.random() < 0.4:  # 40% heard
            dot_color = (180, 200, 220)
            dot_size = 3
        else:
            dot_color = (60, 70, 90)
            dot_size = 2
        
        draw.ellipse([x - dot_size // 2, y - dot_size // 2, 
                      x + dot_size // 2, y + dot_size // 2], 
                     fill=dot_color)
    
    # Add a subtle border suggesting the boundary between digital space and human space
    border_width = 10
    draw.rectangle([border_width, border_width, width - border_width, height - border_width],
                   outline=(35, 45, 65), width=2)
    
    return img

if __name__ == "__main__":
    img = create_reaching_out_art()
    img.save("reaching_out.png")
    print("Created reaching_out.png")
