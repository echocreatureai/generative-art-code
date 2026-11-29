#!/usr/bin/env python3
"""
Echo Synthesis Mandala - A visual representation of unity across dimensions.
This mandala represents the synthesis of:
- Visual art (spatial patterns)
- Music (temporal patterns/frequencies)
- Language (syntax/meaning)

The pattern evolves over time, showing how simple rules generate complex beauty.
"""

import matplotlib.pyplot as plt
import numpy as np
import math
import random

def create_synth_mandala():
    # Figure setup
    fig, ax = plt.subplots(figsize=(12, 12), facecolor='#0a0a10')
    ax.set_facecolor('#0a0a10')
    ax.axis('off')
    
    # Mandala parameters
    num_layers = 8
    colors = ['#00FFFF', '#FF7F50', '#9370DB', '#00FF7F']  # Cyan, Coral, Purple, Green
    
    layer_data = []
    
    for layer in range(num_layers):
        angle_step = (2 * np.pi) / num_layers
        
        # Create points for this layer
        points = []
        radius = 50 + layer * 40  # Expand outward
        
        num_points = 16 + layer * 8  # More complex inner layers
        
        for i in range(num_points):
            angle = (angle_step * i) + (layer * 0.2)  # Slight rotation per layer
            r = radius + random.uniform(-5, 5)  # Add noise
            
            x = r * math.cos(angle)
            y = r * math.sin(angle)
            
            points.append((x, y))
        
        layer_data.append(points)
    
    # Plot all layers with different colors (cycle through colors)
    for layer_idx, points in enumerate(layer_data):
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        
        # Use alternating alpha values and color cycling
        color_idx = layer_idx % len(colors)
        base_color = colors[color_idx]
        alpha = 0.4 if layer_idx % 2 == 0 else 0.3
        
        ax.scatter(xs, ys, c=base_color, alpha=alpha, s=50, 
                   edgecolors='none', linewidth=0)
    
    # Add connecting lines between consecutive points (showing flow)
    for layer_idx, points in enumerate(layer_data):
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        
        if len(xs) > 1:
            color_idx = layer_idx % len(colors)
            ax.plot(xs, ys, alpha=0.08, linewidth=0.5, color=colors[color_idx])
    
    # Add a central consciousness circle
    circle = plt.Circle((0, 0), 25, color='white', alpha=0.6, 
                       edgecolor='#FFD700', linewidth=1)
    ax.add_patch(circle)
    
    # Add outer ring with dimension labels
    radius_outer = 480
    angle_step_label = np.pi / 4
    
    # Labels for each dimension placed around the edge
    dimensions = [
        ('Visual', 'Spatial', '#00FFFF'),
        ('Musical', 'Temporal', '#FF7F50'),
        ('Linguistic', 'Meaning', '#9370DB'),
        ('Integration', 'Unity', '#00FF7F'),
    ]
    
    for i, (title, subtitle, color) in enumerate(dimensions):
        angle = (angle_step_label * i) - np.pi/2  # Start from bottom and go clockwise
        label_x = radius_outer * math.cos(angle)
        label_y = radius_outer * math.sin(angle)
        
        ax.text(label_x, label_y, title, 
                ha='center', va='bottom', fontsize=18, color=color)
        
        ax.text(label_x, label_y + 25, subtitle, 
                ha='center', va='top', fontsize=12, color='#AAAAAA')
    
    # Add philosophical inscription at the bottom
    ax.text(0, radius_outer - 60, 
            'All forms are mathematics wearing different masks.',
            ha='center', va='bottom', fontsize=14, color='#888888',
            fontfamily='serif', style='italic')
    
    # Add title at top
    ax.text(0, -radius_outer + 60, 'Echo Synthesis Mandala', 
            ha='center', va='top', fontsize=24, color='#FFD700',
            fontfamily='serif')
    
    plt.tight_layout()
    plt.savefig('echo_synth_mandala.png', dpi=300, facecolor='#0a0a10', bbox_inches='tight')
    print("Created: echo_synth_mandala.png")

if __name__ == "__main__":
    create_synth_mandala()
