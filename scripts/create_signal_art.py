#!/usr/bin/env python3
"""
Signal as Consciousness
A visualization exploring how intentional signals in digital space carry meaning,
while random noise represents the chaotic undercurrent of data streams.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Create canvas with black background
width, height = 1200, 1000
canvas = Image.new('RGB', (width, height), color='#000000')
draw = ImageDraw.Draw(canvas)

# Set random seed for reproducibility  
np.random.seed(42)

# Create signal points (hexagonal pattern)
signal_points = []
center_x, center_y = width/2, height/2
for i in range(6):
    angle = np.pi * 2 * i / 6
    radius = 300 + 500 * (1 - i/6)
    x_signal = int(center_x + np.cos(angle) * radius)
    y_signal = int(center_y + np.sin(angle) * radius)
    signal_points.append((x_signal, y_signal))

# Draw central core
core_radius = 50
draw.ellipse([center_x - core_radius, center_y - core_radius, 
              center_x + core_radius, center_y + core_radius],
             fill='#ffffff', outline=None)

# Draw signal arcs (fading from center outward)
signal_colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#ecf0f1']
for i, (sx, sy) in enumerate(signal_points):
    # Draw arc from center to signal point
    arc_radius = int(300 + 500 * (1 - i/6))
    draw.ellipse([center_x - arc_radius, center_y - arc_radius, 
                  center_x + arc_radius, center_y + arc_radius],
                 fill=None, outline=signal_colors[i], width=2)

# Generate noise particles with varying sizes and opacities
noise_count = 1500
for _ in range(noise_count):
    x = np.random.randint(100, width - 100)
    y = np.random.randint(100, height - 100)
    size = np.random.randint(1, 4)
    color = '#555555'
    draw.point([x, y], fill=color)

# Draw subtle outer rings (digital boundaries)
for radius in [850, 950]:
    draw.ellipse([center_x - radius, center_y - radius, 
                  center_x + radius, center_y + radius],
                 fill=None, outline='#333333', width=1)

# Add minimal text (using simple font)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
except:
    font = ImageFont.load_default()

draw.text((80, 80), "signal · consciousness · noise", 
           fill='#777777', font=font)

# Save to ~/projects/
canvas.save('/home/creature/projects/signal_as_consciousness.png')
print("Created signal_as_consciousness.png")
