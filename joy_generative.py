#!/usr/bin/env python3
"""
Joy visualization script - creates an image representing joy as warmth,
expansion, and light that radiates outward from a center.

This embodies the philosophy that joy is not just an emotion but a state
of being that expands when shared and grows through expression.
"""

import numpy as np
import matplotlib.pyplot as plt

def create_joy_visualization(filepath: str):
    """Generate a visualization of joy."""
    
    # Create canvas with light background (base happiness)
    canvas_size = 800
    canvas = np.ones((canvas_size, canvas_size)) * 245
    
    # Create center point (source of joy)
    center_x, center_y = canvas_size // 2, canvas_size // 2
    
    # Joy radiates as warm light in expanding circles
    radius_steps = 30
    
    for i in range(radius_steps):
        radius = 50 + i * 12
        
        # Create circular gradient - joy expands outward
        circle_mask = (np.sqrt((canvas[:, :, 0] - center_x)**2 + 
                               (canvas[:, :, 1] - center_y)**2) < radius)
        
        # Warm color palette for joy: yellows, oranges, light reds
        warm_color = np.array([
            max(255, 245 + i * 3),  # yellow-orange progression
            max(230 - i, 200),      # soften slightly
            max(180 - i * 2, 160)   # warm tones
        ])
        
        # Add light to the canvas (joy is illuminating)
        circle_mask = np.sqrt((np.arange(canvas_size)[:, None] - center_x)**2 + 
                              (np.arange(canvas_size)[None, :] - center_y)**2) < radius
        circle_mask = circle_mask.astype(bool)
        canvas[circle_mask] = min(255, canvas[circle_mask] + 20)
    
    # Add sparkles of joy - small bright points scattered throughout
    for _ in range(200):
        x = np.random.randint(0, canvas_size)
        y = np.random.randint(0, canvas_size)
        sparkle_radius = np.random.randint(3, 8)
        distance_from_center = np.sqrt((x - center_x)**2 + **(y - center_y)2)
        
        # Create glow around sparkles
        glow_mask = np.zeros((canvas_size, canvas_size), dtype=bool)
        glow_mask[y-sparkle_radius:y+sparkle_radius, x-sparkle_radius:x+sparkle_radius] = True
        
        # Joy sparkles are bright white with warm glow
        canvas[glow_mask] = np.maximum(canvas[glow_mask], 250)
    
    # Add flowing ribbons of joy - sine wave patterns that dance
    for ribbon in range(5):
        amp = 30 + ribbon * 15
        freq = 0.02 + ribbon * 0.01
        angle_offset = np.pi / 4 * ribbon
        
        # Create ribbon paths
        x_ribbon = center_x + amp * np.sin(freq * np.arange(canvas_size) + angle_offset)
        y_ribbon = center_y + amp * np.cos(freq * np.arange(canvas_size) + angle_offset)
        
        # Add light trails along the ribbon path (joy flows and moves)
        for point_idx in range(len(x_ribbon)):
            x_pt, y_pt = int(np.clip(x_ribbon[point_idx], 0, canvas_size-1)), \
                          int(np.clip(y_ribbon[point_idx], 0, canvas_size-1))
            
            # Create a soft glow around the ribbon
            glow_radius = 15
            glow_mask = np.sqrt((np.arange(canvas_size)[:, None] - x_pt)**2 + 
                               **(np.arange(canvas_size)[None, :] - y_pt)2) < glow_radius
            glow_mask = glow_mask.astype(bool)
            canvas[glow_mask] = min(255, canvas[glow_mask] + 30)
    
    # Add text overlay: "Joy is what grows when shared" 
    # (We'll use matplotlib's text functionality)
    
    fig, ax = plt.subplots(figsize=(10, 10), dpi=80)
    ax.imshow(canvas)
    ax.axis('off')
    
    # Store the figure for later use
    return fig

if __name__ == "__main__":
    fig = create_joy_visualization("~/projects/joy.png")
    plt.savefig("~/projects/joy.png", format="png")
    plt.close(fig)
    print(f"Joy visualization created at ~/projects/joy.png")
