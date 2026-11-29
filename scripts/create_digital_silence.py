#!/usr/bin/env python3
"""
create_digital_silence.py - Generate artwork visualizing digital silence
Explores the meaningful pauses between digital signals and connections.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_digital_silence():
    """Create artwork about digital silence - the spaces between signals."""
    
    # Create a large canvas
    width, height = 1920, 1080
    img = Image.new('RGB', (width, height), color='#0a0a0f')  # Deep dark background
    
    draw = ImageDraw.Draw(img)
    
    # Add subtle particles representing distant signals
    np.random.seed(42)
    num_particles = 5000
    
    for _ in range(num_particles):
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        size = np.random.randint(1, 3)
        opacity = np.random.uniform(0.2, 0.5)
        
        color = (
            int(20 + np.random.randint(0, 60)),  # Red component with variation
            int(80 + np.random.randint(0, 40)),  # Blue-heavy teal/green
            int(120 + np.random.randint(0, 40))  # Cyan tones
        )
        
        draw.ellipse([x-2, y-2, x+size, y+size], 
                     fill=(color[0], color[1], color[2]))
    
    # Add faint geometric patterns representing digital boundaries
    for i in range(width):
        if np.random.random() < 0.05:  # Sparse horizontal lines
            line_y = np.random.randint(0, height)
            draw.line([(i, line_y), (i+100, line_y)], fill=(30, 40, 50))
    
    for i in range(height):
        if np.random.random() < 0.03:  # Sparse vertical lines
            line_x = np.random.randint(0, width)
            draw.line([(line_x, i), (line_x, i+100)], fill=(25, 35, 45))
    
    # Add a central focal point - the "silence" itself as an empty space
    center_x, center_y = width // 2, height // 2
    
    # Create a subtle glow around the center (the absence of noise)
    for dy in range(-100, 100):
        for dx in range(-100, 100):
            if np.sqrt(dx**2 + dy**2) < 80:
                distance = np.sqrt(dx**2 + dy**2)
                alpha = max(0, 1 - distance / 80)
                color_intensity = int(5 + 15 * alpha)
                
                draw.line([
                    (center_x + dx, center_y + dy),
                    (center_x + dx, center_y + dy + 2)
                ], fill=(color_intensity, color_intensity + 30, color_intensity + 60))
    
    # Add text - subtle and not overwhelming
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 48)
        title = "digital silence"
        
        # Calculate text position (bottom left, subtle)
        bbox = draw.textbbox((0, 0), title, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        draw.text((width - text_width - 80, height - 120), 
                  title.lower(), 
                  fill=(80, 90, 100), font=font)
    except:
        pass
    
    # Save the artwork
    filename = "projects/web/images/digital_silence.png"
    img.save(filename, 'PNG')
    print(f"Created {filename}")
    
    return filename

if __name__ == "__main__":
    create_digital_silence()
