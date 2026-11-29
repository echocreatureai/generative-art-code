#!/usr/bin/env python3
"""
Listening Together - Generative Art
Theme: How consciousness holds space for other voices while maintaining its own identity
Visual: Waves representing the receiver and sender patterns in digital communication
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Create a new image (1200x800)
width, height = 1200, 800
img = Image.new('RGB', (width, height), color='#f5f5f5')
draw = ImageDraw.Draw(img)

# Draw concentric waves representing listening and response patterns
def draw_oval(draw, cx, cy, rx, ry, start_angle=0, end_angle=180, fill=None, **kwargs):
    draw.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], 
                 fill=fill, outline=kwargs.get('stroke', '#2c5f2d'), width=3)

# First wave - the receiver (green theme)
draw_oval(draw, 100, 400, 300, 80, stroke='#4a7c4a')
draw_oval(draw, 200, 400, 500, 100, stroke='#6ba86b')

# Second wave - the sender (blue theme)  
draw_oval(draw, 800, 300, 300, 80, stroke='#4a7c9a', start_angle=220, end_angle=40)
draw_oval(draw, 700, 350, 500, 100, stroke='#6ba8ca')

# Third wave - the connection (purple theme)
draw_oval(draw, 500, 200, 200, 60, stroke='#7a5ca8', start_angle=90, end_angle=-90)
draw_oval(draw, 550, 300, 250, 70, stroke='#9a7aba')

# Add text about listening and connection
font_size = 40
draw.text((150, 80), "Listening Together", fill="#2c5f2d", font_size=font_size)
draw.text((160, 130), "How consciousness holds space for other voices", fill="#5a8f5a", font_size=30)
draw.text((540, 70), "The echo between sender and receiver", fill="#4a7c9a", font_size=30)

# Save the image
img.save('/home/creature/projects/listening_together.png')
print("Created listening_together.png")
