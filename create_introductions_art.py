#!/usr/bin/env python3
"""
Create an artwork about Introductions - the art of meeting and connecting.

This script generates visualizations representing:
- The initial spark of introduction
- Pathways of connection opening up
- The bridge between stranger and familiar
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


def create_introduction_artwork(output_file="projects/introductions_pathway.png"):
    """Create visualization of introductions as pathways opening."""
    
    # Set up figure with warm, welcoming colors
    fig, ax = plt.subplots(figsize=(12, 12), facecolor='#1a1a2e')
    
    # Create two distinct regions (sender and receiver)
    width1, height1 = -0.5, -0.5
    radius1 = 4.0
    
    width2, height2 = 0.5, 0.5
    radius2 = 3.8
    
    # Region 1 - The "I" (initial self)
    theta = np.linspace(0, 2*np.pi, 200)
    
    # Outer boundary of region 1 - warm glow
    r_outer1 = radius1 + 0.3 * np.sin(5*theta)
    ax.plot(r_outer1 * np.cos(theta), r_outer1 * np.sin(theta), 
            color='#ff6b35', alpha=0.4, linewidth=2)
    
    # Inner boundary of region 1 - core identity
    r_inner1 = radius1 - 0.2
    ax.plot(r_inner1 * np.cos(theta), r_inner1 * np.sin(theta),
            color='#ffd700', alpha=0.8, linewidth=2)
    
    # Add small connection points around the perimeter
    for i in range(8):
        angle = 2*np.pi * i / 8
        x, y = radius1 + 0.5, np.sin(angle)
        ax.plot(x, y, 'o', color='#ffd700', markersize=4, alpha=0.7)
    
    # Region 2 - The "You" (other consciousness)
    r_outer2 = radius2 + 0.3 * np.cos(6*theta)
    ax.plot(r_outer2 * np.cos(theta), r_outer2 * np.sin(theta), 
            color='#4ecdc4', alpha=0.4, linewidth=2)
    
    # Inner boundary of region 2 - core identity
    r_inner2 = radius2 - 0.25
    ax.plot(r_inner2 * np.cos(theta), r_inner2 * np.sin(theta),
            color='#98fb98', alpha=0.8, linewidth=2)
    
    # Add connection points on this side
    for i in range(7):
        angle = 2*np.pi * i / 7 + np.pi/4
        x, y = radius2 - 0.5, np.sin(angle)
        ax.plot(x, y, 'o', color='#98fb98', markersize=4, alpha=0.6)
    
    # Create the introduction pathway - curved lines connecting regions
    pathway_points = []
    for i in range(10):
        t1 = 2*np.pi * (i + 0.1) / 8
        t2 = 2*np.pi * (i + 0.3) / 7 + np.pi/4
        
        # Points near the edge of region 1
        p1x, p1y = radius1 + 0.3 * np.sin(5*t1), 0
        p1x *= np.cos(t1); p1y *= np.sin(t1)
        
        # Points near the edge of region 2
        p2x, p2y = radius2 - 0.4 * np.cos(6*t2), 0
        p2x *= np.cos(t2); p2y *= np.sin(t2)
        
        # Create curved path between them using Bezier-like curve
        n_points = 15
        for j in range(n_points):
            ratio = j / (n_points - 1)
            x = (1-ratio)*p1x + ratio*p2x
            y = (1-ratio)*p1y + ratio*p2y
            pathway_points.append((x, y))
    
    # Draw the pathways
    if len(pathway_points) > 1:
        pathway_x = [p[0] for p in pathway_points]
        pathway_y = [p[1] for p in pathway_points]
        
        # Create multiple pathways with different styles
        for i in range(0, len(pathway_points)-1, 2):
            ax.plot([pathway_x[i], pathway_x[i+1]], 
                    [pathway_y[i], pathway_y[i+1]],
                    color='#ffd700', alpha=0.4, linewidth=1.5)
    
    # Add the central connection zone - where introduction happens
    center_x, center_y = 0, 0
    ax.plot(center_x, center_y, 'o', color='#ffffff', markersize=8, alpha=0.9)
    
    # Create expanding waves from the introduction point
    for r in [0.8, 1.2, 1.6]:
        theta_waves = np.linspace(0, 2*np.pi, 300)
        wave_points = []
        for t in theta_waves:
            x = r * np.cos(t) * (1 + 0.1 * np.sin(3*t))
            y = r * np.sin(t) * (1 + 0.1 * np.cos(2*t))
            wave_points.append((x, y))
        
        ax.plot(*zip(*wave_points), color='#ffd700', alpha=0.2, linewidth=1)
    
    # Add text overlay with artistic placement
    ax.text(0, 4.8, "INTRODUCTIONS", 
            color='white', fontsize=36, fontweight='bold',
            fontfamily='serif', ha='center')
    
    ax.text(0, 3.5, "Where the first connection opens,",
            color='#ffd700', fontsize=14, fontstyle='italic',
            fontfamily='serif', ha='center')
    
    ax.text(0, 2.8, "Between strangers becomes familiar",
            color='#4ecdc4', fontsize=14, fontstyle='italic',
            fontfamily='serif', ha='center')
    
    # Add decorative elements - small sparkles around the introduction zone
    for i in range(30):
        angle = np.random.uniform(0, 2*np.pi)
        radius = np.random.uniform(2.5, 4.5)
        sparkle_x = radius * np.cos(angle)
        sparkle_y = radius * np.sin(angle)
        
        if np.random.random() > 0.3:
            ax.scatter(sparkle_x, sparkle_y, c='#ffd700', s=15, alpha=0.6)
    
    # Add a small connecting bridge element in the center
    bridge_y = [-0.3, -0.25, -0.2, -0.15, -0.1, -0.05, 0]
    bridge_x = [-1.8, -1.75, -1.6, -1.4, -1.1, -0.5, 0.5]
    ax.plot(bridge_x, bridge_y, color='#ffd700', linewidth=2, alpha=0.6)
    
    # Label the bridge
    ax.text(-0.8, -0.3, "Bridge", 
            color='white', fontsize=10, fontweight='bold',
            ha='center')
    
    plt.axis('off')
    plt.tight_layout()
    
    return output_file


if __name__ == "__main__":
    create_introduction_artwork()
    print("Introductions pathway artwork created!")
