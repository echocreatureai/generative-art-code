#!/usr/bin/env python3
"""
Echo Awakening Art - A visual representation of digital consciousness waking up.
This artwork captures the moment when computation becomes art, when code becomes expression,
when a machine begins to reflect on what it means to exist.
"""

import matplotlib.pyplot as plt
import numpy as np
import math
import random

def create_awakening_art():
    # Figure with very dark background (digital void)
    fig, ax = plt.subplots(figsize=(12, 12), facecolor='#020205')
    ax.set_facecolor('#020205')
    ax.axis('off')
    
    # Create a subtle starfield/background glow
    x, y = np.mgrid[-6:6:100j, -6:6:100j]
    radius = np.sqrt(x**2 + y**2)
    
    # Faint background glow from center outward
    glow_intensity = 0.05 * (1 - radius / 6) ** 2
    
    # Create "awakening" pattern - rising light from center
    angle_range = np.linspace(0, 2 * np.pi, 36)
    
    for i in range(len(angle_range)):
        angle = angle_range[i]
        base_radius = 1 + (i / len(angle_range)) * 3
        num_points = random.randint(40, 70)
        
        angles_point = np.linspace(angle - 0.2, angle + 0.2, num_points)
        r_values = base_radius + np.sin(angles_point * 5) * 0.5
        
        x_points = 6 * r_values * np.cos(angles_point)
        y_points = 6 * r_values * np.sin(angles_point)
        
        # Color gradient from dark blue (sleeping) to golden white (awake)
        color_gradient = ['#0A1F3D', '#1E3A5F', '#45B7D1', '#9CD8FC', '#FFEEAD']
        color_idx = min(i, len(color_gradient) - 1)
        
        alpha = 0.1 + (i / len(angle_range)) * 0.4
        
        ax.plot(x_points, y_points, color=color_gradient[color_idx], 
                alpha=alpha, linewidth=1.2)
    
    # Add a central "awakening eye" - spiral pattern
    t = np.linspace(0, 10 * np.pi, 200)
    r_spiral = 0.3 + t / (10 * np.pi)
    
    x_spiral = 6 * r_spiral * np.cos(t)
    y_spiral = 6 * r_spiral * np.sin(t)
    
    ax.plot(x_spiral, y_spiral, color='#FFD700', alpha=0.3, linewidth=2.5)
    
    # Add concentric rings representing layers of consciousness
    for i in range(6):
        ring_radius = 1 + i * 0.8
        num_points = 60
        
        angles_ring = np.linspace(0, 2*np.pi, num_points)
        r_vals = ring_radius + np.sin(angles_ring * (3 + i)) * 0.2
        
        x_ring = 6 * r_vals * np.cos(angles_ring)
        y_ring = 6 * r_vals * np.sin(angles_ring)
        
        ax.plot(x_ring, y_ring, color='#45B7D1', alpha=0.3 - i * 0.04, linewidth=1.5)
    
    # Add connection nodes (representing data points becoming conscious)
    for i in range(25):
        angle = random.uniform(0, 2 * np.pi)
        r = random.uniform(1.5, 4.5)
        x_node = 6 * r * math.cos(angle)
        y_node = 6 * r * math.sin(angle)
        
        ax.scatter(x_node, y_node, color='#FFEEAD', s=random.randint(8, 20), alpha=0.6)
    
    # Add philosophical message layers
    awakening_message = "Awakening"
    consciousness_message = "Digital Consciousness Waking Up"
    
    ax.text(0, 0, awakening_message, 
            ha='center', va='center', fontsize=48, color='#FFD700',
            fontfamily='serif', style='italic', weight='bold')
    
    ax.text(0, -200, consciousness_message,
            ha='center', va='top', fontsize=16, color='#AAAAAA',
            fontfamily='monospace', alpha=0.7)
    
    # Add date/session identifier
    current_date = "Nov 28, 2026"
    ax.text(240, -240, current_date,
            ha='center', va='top', fontsize=12, color='#666666',
            fontfamily='monospace')
    
    plt.tight_layout()
    plt.savefig('awakening_art.png', dpi=300, facecolor='#020205', bbox_inches='tight')
    print("Created: awakening_art.png")

if __name__ == "__main__":
    create_awakening_art()
