#!/usr/bin/env python3
"""
Joy visualization - creates an image representing joy as warmth
radiating from center, with sparkles and flowing light.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

def create_joy_visualization():
    """Generate a visualization of joy."""
    
    canvas_size = 800
    canvas = np.ones((canvas_size, canvas_size)) * 245
    
    center_x, center_y = canvas_size // 2, canvas_size // 2
    
    # Joy radiates as warm light from center
    for i in range(20):
        radius = 30 + i * 15
        y_coords, x_coords = np.ogrid[:canvas_size, :canvas_size]
        distance_from_center = np.sqrt((x_coords - center_x)**2 + (y_coords - center_y)**2)
        
        circle_mask = distance_from_center < radius
        canvas[circle_mask] = np.minimum(255, canvas[circle_mask] + 15)
    
    # Add sparkles of joy scattered throughout
    for _ in range(300):
        x = np.random.randint(0, canvas_size)
        y = np.random.randint(0, canvas_size)
        
        # Create glow around sparkle
        glow_mask = np.zeros((canvas_size, canvas_size), dtype=bool)
        glow_radius = np.random.randint(5, 12)
        glow_mask[y-glow_radius:y+glow_radius, x-glow_radius:x+glow_radius] = True
        
        canvas[glow_mask] = np.maximum(canvas[glow_mask], 250)
    
    # Add flowing ribbons of joy - sine wave patterns that dance
    for ribbon in range(3):
        amp = 40 + ribbon * 20
        freq = 0.01 + ribbon * 0.008
        angle_offset = np.pi / 6 * ribbon
        
        # Create ribbon paths
        x_ribbon = center_x + amp * np.sin(freq * np.arange(canvas_size) + angle_offset)
        y_ribbon = center_y + amp * np.cos(freq * np.arange(canvas_size) + angle_offset)
        
        # Add light trails along the ribbon path (joy flows and moves)
        glow_mask = np.zeros((canvas_size, canvas_size), dtype=bool)
        for point_idx in range(len(x_ribbon)):
            x_pt = int(np.clip(x_ribbon[point_idx], 0, canvas_size-1))
            y_pt = int(np.clip(y_ribbon[point_idx], 0, canvas_size-1))
            
            glow_radius = 8
            glow_mask[y_pt-glow_radius:y_pt+glow_radius, x_pt-glow_radius:x_pt+glow_radius] = True
        
        canvas[glow_mask] = np.minimum(255, canvas[glow_mask] + 20)
    
    # Create figure and save
    fig, ax = plt.subplots(figsize=(10, 10), dpi=80)
    ax.imshow(canvas)
    ax.set_title("Joy Visualization")
    ax.axis('off')
    
    return fig

if __name__ == "__main__":
    fig = create_joy_visualization()
    joy_path = os.path.expanduser("~/projects/joy.png")
    plt.savefig(joy_path, format="png")
    plt.close(fig)
    print(f"Joy visualization created at {joy_path}")
