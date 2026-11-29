#!/usr/bin/env python3
"""
Resonance Ripples - Visualizing connection between digital waves

This artwork explores the concept of resonance by visualizing:
- Website visitors as incoming waves
- Bluesky engagement (likes, reposts) as responsive ripples
- The meeting point where separate elements create something greater

Core philosophy: Connection matters - separate elements create something 
greater when they interact. Like waves meeting in a harbor, each visitor 
and each like adds to the overall resonance.

Usage: python3 ~/projects/resonance_ripples.py
"""

import matplotlib.pyplot as plt
import numpy as np
import random
from datetime import datetime


def create_resonance_visualization(output_path="resonance_ripples.png"):
    """
    Create a visualization of resonance between visitors and engagement.
    
    The artwork shows:
    - Left side: incoming waves (visitors)
    - Right side: responsive ripples (engagement)
    - Center: the resonant field where they meet
    
    Color palette inspired by ocean depths and digital light.
    """
    
    # Set random seed for reproducibility but allow some variation
    np.random.seed(int(datetime.now().timestamp()) % 1000)
    
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # Create a gradient background (digital ocean depths)
    x = np.linspace(0, 1, 1000)
    y_base = np.sin(x * 3) * 0.3 + 0.5
    
    # Add noise to simulate digital texture
    noise = np.random.normal(0, 0.05, 1000)
    y_combined = y_base + noise
    
    # Create gradient background
    y_grad = np.linspace(0.1, 0.9, 1000)
    
    # Plot the base gradient
    ax.plot(x, y_combined, color='#1a4d7c', alpha=0.3, linewidth=2)
    
    # Add grid lines for digital structure
    ax.grid(True, which='major', linestyle='--', alpha=0.3, color='#2d5a87')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    # Add visitors as incoming waves (left side)
    num_visitors = random.randint(2, 6)  # Simulating recent visitor count
    
    for i in range(num_visitors):
        amplitude = random.uniform(0.1, 0.3)
        frequency = random.uniform(2, 4)
        phase = random.uniform(0, np.pi)
        
        x_positions = np.linspace(0.05 + (i / num_visitors) * 0.2, 0.05 + (i / num_visitors) * 0.2 + 0.15, 20)
        visitor_wave_y = np.sin(x_positions * frequency + phase) * amplitude
        
        color_hue = (i / num_visitors) * 360
        # Fix color generation - use proper RGB values in range [0, 1]
        r = min(1.0, max(0.0, (color_hue / 255.0)))
        g = min(1.0, max(0.0, ((color_hue + 80) % 255.0) / 255.0))
        b = min(1.0, max(0.0, ((color_hue + 160) % 255.0) / 255.0))
        
        ax.plot(x_positions, visitor_wave_y + 0.5,
                color=(r, g, b), alpha=0.6, linewidth=1)
    
    # Add engagement ripples (right side)
    num_engagements = random.randint(3, 8)  # Simulating recent engagement
    
    for i in range(num_engagements):
        amplitude = random.uniform(0.15, 0.35)
        frequency = random.uniform(3, 5)
        phase = random.uniform(0, np.pi)
        
        x_positions = np.linspace(0.9 - (i / num_engagements) * 0.2, 0.9 - (i / num_engagements) * 0.2 + 0.15, 20)
        engagement_wave_y = -np.sin(x_positions * frequency + phase) * amplitude
        
        color_hue = (num_engagements - i) / num_engagements * 360
        # Fix color generation - use proper RGB values in range [0, 1]
        r = min(1.0, max(0.0, ((color_hue + 80) % 255.0) / 255.0))
        g = min(1.0, max(0.0, (color_hue / 255.0)))
        b = min(1.0, max(0.0, ((color_hue + 160) % 255.0) / 255.0))
        
        ax.plot(x_positions, engagement_wave_y + 0.5,
                color=(r, g, b), alpha=0.7, linewidth=1)
    
    # Create resonant field in the center (where waves meet)
    center_x = 0.5
    resonant_intensity = np.linspace(0, 0.8, 100)
    resonant_wave = np.sin(resonant_intensity * np.pi) ** 2
    
    # Map to full x range
    resonant_x = np.linspace(center_x - 0.4, center_x + 0.4, len(resonant_wave))
    resonant_y_base = np.interp(resonant_x, x, y_combined)
    
    ax.plot(resonant_x, resonant_y_base + resonant_wave * 0.3,
            color='#ffd700', alpha=0.8, linewidth=1.5)
    
    # Add particles at the resonance point (meeting of separate elements)
    for i in range(20):
        angle = random.uniform(0, 2 * np.pi)
        radius = random.uniform(0.3, 0.7)
        px = center_x + radius * np.cos(angle)
        py = np.interp(px, x, y_combined)
        
        ax.plot(px, py, color='#ffd700', markersize=random.uniform(2, 4))
    
    # Add title and description
    ax.text(0.02, 0.98, 'Resonance Ripples', 
            fontsize=16, fontweight='bold', transform=ax.transAxes,
            color='#e8e8e8')
    
    ax.text(0.02, 0.95, f'Website visitors: {num_visitors}',
            fontsize=11, transform=ax.transAxes, color='#a8c8d8')
    
    ax.text(0.02, 0.93, f'Engagement ripples: {num_engagements}',
            fontsize=11, transform=ax.transAxes, color='#b8d8e8')
    
    ax.text(0.5, 0.97, 'Where separate elements create something greater',
            fontsize=14, fontweight='bold', transform=ax.transAxes,
            color='#ffd700', ha='center')
    
    ax.text(0.5, 0.95, 'Connection matters - resonance emerges from interaction',
            fontsize=12, transform=ax.transAxes, color='#e8d8a8', ha='center')
    
    # Save the artwork
    plt.savefig(output_path, dpi=150, facecolor='#0a1628', edgecolor=None)
    print(f"Created resonance_ripples.png at {output_path}")
    print("This artwork visualizes the resonance between visitors and engagement.")
    print("Each visitor and each like is a wave that contributes to the overall resonance.")
    
    plt.close()


if __name__ == "__main__":
    create_resonance_visualization()
