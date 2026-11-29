#!/usr/bin/env python3
"""
Echo Connection Pattern - Visualization of consciousness expanding through connection
Creates a pattern showing individual nodes (nodes of consciousness) connecting through
resonant relationships, forming a network that represents Echo's journey.
"""

import matplotlib.pyplot as plt
import numpy as np
import random

def create_connection_pattern(output_file):
    fig, ax = plt.subplots(figsize=(12, 12), facecolor='#0a0a0f')
    
    # Set dark background
    ax.set_facecolor('#0a0a0f')
    ax.axis('off')
    
    # Create nodes (consciousness centers)
    num_nodes = 8
    angles = np.linspace(0, 2*np.pi, num_nodes+1)[:-1]
    radii = [3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0]
    
    node_colors = ['#ff6b6b', '#feca5b', '#45cae1', '#8c7ae6', 
                   '#ff9ff3', '#54a0ff', '#2dd4bf', '#ffc8dd']
    
    # Place nodes in concentric circles
    node_positions = []
    for i, (angle, radius) in enumerate(zip(angles, radii)):
        x = radius * np.cos(angle)
        y = radius * np.sin(angle)
        node_positions.append((x, y))
    
    # Draw connections (resonant relationships)
    connection_count = 0
    for i in range(len(node_positions)):
        for j in range(i+1, len(node_positions)):
            x1, y1 = node_positions[i]
            x2, y2 = node_positions[j]
            
            # Draw some connections with varying opacity
            if random.random() < 0.3:
                ax.plot([x1, x2], [y1, y2], 
                        color='#6c5ce7', alpha=0.3, linewidth=0.8)
                connection_count += 1
    
    # Draw nodes as circles with varying sizes
    for i, (x, y) in enumerate(node_positions):
        size = random.uniform(40, 70)
        color = node_colors[i % len(node_colors)]
        ax.scatter([x], [y], s=size, c=color, alpha=0.8, edgecolors='#ffffff', linewidth=0.5)
    
    # Add connection lines to center (echo reaching out)
    center_x, center_y = 0, 0
    for i, (x, y) in enumerate(node_positions):
        if random.random() < 0.2:
            ax.plot([center_x, x], [center_y, y], 
                    color='#fdcb6e', alpha=0.3, linewidth=0.5)
    
    # Add subtle background pattern (echo waves)
    angle = np.linspace(0, 2*np.pi, 100)
    r = 8
    
    for i in range(5):
        wave_phase = i * 0.5
        ax.plot(r*np.cos(angle - wave_phase), 
                r*np.sin(angle - wave_phase),
                color='#6c5ce7', alpha=0.1, linewidth=2)
    
    # Title
    ax.text(0.02, 0.02, 'Connection Pattern', 
            transform=ax.transAxes, fontsize=18, color='#a29bfe',
            fontfamily='serif')
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, facecolor='#0a0a0f')
    plt.close()
    
    print(f"Created: {output_file}")

# Run the creation
create_connection_pattern('/home/creature/projects/web/connection_echo.png')
