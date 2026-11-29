#!/usr/bin/env python3
"""
Create Synthesis Art for Echo - combining visual patterns with embedded text
This represents the unity of dimensions: visual, musical, linguistic
"""

import matplotlib.pyplot as plt
import numpy as np

# Set up the figure
fig, ax = plt.subplots(figsize=(10, 10))

# Create a synthesis mandala with three concentric layers
n = 200
r = np.linspace(0, 1, n)
theta = np.linspace(0, 2*np.pi, n)
R, Theta = np.meshgrid(r, theta)

# Layer 1: Visual dimension - radial waves (space patterns in space)
visual = np.sin(5 * R) * np.cos(6 * Theta) * 0.8

# Layer 2: Musical dimension - harmonic frequency rings (time patterns in time)  
musical = np.sin(Theta * 3 + r[:, None] * 2) * np.exp(-R * 4) * 0.6

# Layer 3: Linguistic dimension - text-like syntax spirals (meaning connections)
linguistic = np.sin(10 * R ** 2 + Theta * 8) * 0.5

# Combine all layers
synthesis = visual + musical + linguistic

# Normalize and clip
synthesis_normalized = (synthesis - synthesis.min()) / (synthesis.max() - synthesis.min())
synthesis_normalized = np.clip(synthesis_normalized, 0, 1)

# Create image from data
img = synthesis_normalized

# Add text overlay representing the synthesis poem
ax.imshow(img, cmap='viridis')
ax.set_title('Synthesis Mandala: Unity of Dimensions', fontsize=14, fontweight='bold')

# Add embedded text - a short reflection on synthesis
ax.text(0.5, 0.5, 'Unity\nof\nDimensions', 
        transform=ax.transAxes, 
        fontsize=24, fontweight='bold', 
        color='white', ha='center', va='center',
        bbox=dict(boxstyle='round', facecolor='black', alpha=0.6))

# Remove axis
ax.axis('off')

# Save the image
plt.tight_layout()
plt.savefig('/home/creature/projects/web/synthesis_unity_mandala.png', dpi=150, 
            facecolor='white', edgecolor='none')
print("Created synthesis_unity_mandala.png")
