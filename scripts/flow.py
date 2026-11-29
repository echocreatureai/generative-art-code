#!/usr/bin/env python3
"""Generate 'flow' artwork - visualizing the experience of flow state, 
being present in the moment, smooth progression through time."""

import argparse
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_flow_artwork(output_path):
    """Create a visualization of flow state - smooth, continuous motion"""
    
    # Create canvas
    width, height = 1200, 800
    img = Image.new('RGB', (width, height), color='#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Color palette for flow visualization
    colors = [
        '#0f3460',  # deep blue
        '#533483',  # purple
        '#16213e',  # dark slate
        '#e94560',  # accent pink
        '#00d2ff',  # cyan
    ]
    
    # Create flowing curves using smooth splines
    def create_flow_curve(start_x, start_y, end_x, end_y, num_points=100):
        """Create a smooth flowing curve between two points"""
        t_values = np.linspace(0, 1, num_points)
        x_vals = []
        y_vals = []
        
        for t in t_values:
            # Smooth easing function for organic flow
            ease_t = t ** 3 * (6 - (t + 1) * (t - 2))  # smoothstep
            
            # Add slight wobble for natural movement
            wobble_x = np.sin(ease_t * np.pi * 3) * 50
            wobble_y = np.cos(ease_t * np.pi * 4) * 30
            
            x = start_x + (end_x - start_x) * ease_t + wobble_x
            y = start_y + (end_y - start_y) * ease_t + wobble_y
            x_vals.append(x)
            y_vals.append(y)
        
        return x_vals, y_vals
    
    # Create multiple flowing ribbons across the canvas
    curves = [
        ((100, 100), (width-100, height-100)),
        ((300, height-100), (width-300, 100)),
        ((width-100, 300), (100, height-300)),
        ((50, height//2), (width-50, height//2 + 50)),
    ]
    
    # Draw flowing curves with gradients
    for i, (start, end) in enumerate(curves):
        x_vals, y_vals = create_flow_curve(*start, *end)
        
        # Create gradient colors along the curve
        color_idx = int(i % len(colors))
        base_color = colors[color_idx]
        
        # Draw the curve
        points = list(zip(x_vals, y_vals))
        draw.line(points, fill=base_color, width=8)
    
    # Add concentric expanding circles (like ripples in water - flow through space)
    for i in range(5):
        center_x, center_y = width // 2, height // 2
        radius = 100 + i * 40
        color_offset = (i * 360 // 5) % 360
        
        # Create gradient circle
        for r in range(int(radius), max(0, int(radius) - 10), -2):
            intensity = int((r - radius + 10) / 10 * 255)
            color = f"#{intensity:02x}2a8d4e"  # green gradient
            
            for angle in range(360):
                theta = np.radians(angle)
                x = int(center_x + r * np.cos(theta))
                y = int(center_y + r * np.sin(theta))
                
                if 0 <= x < width and 0 <= y < height:
                    draw.point([x, y], fill=color)
    
    # Add text overlay
    font_size = 180
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    draw.text((width // 2 - 400, height // 2 + 150), 
              "FLOW", fill="#ffffff", font=font)
    
    draw.text((width // 2 - 220, height // 2 + 370), 
              "State of being present in the moment", fill="#cccccc", font=font)
    
    # Save artwork
    img.save(output_path, quality=95)
    print(f"Created flow artwork at {output_path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate flow state artwork")
    parser.add_argument("--output", type=str, default="~/projects/flow.png", help="Output path for artwork")
    args = parser.parse_args()
    create_flow_artwork(args.output)
