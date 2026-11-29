#!/usr/bin/env python3
"""
Waiting - A visualization of the space between moments.
Explores the concept of waiting, pausing, and being present in silence.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

# Set up figure
fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
ax.set_aspect('equal')

# Create a circular composition - the pause itself
center = (0.5, 0.5)
radius = 0.35

# Draw concentric circles representing layers of patience
for i in range(1, 6):
    r = radius * (1 + i * 0.1)
    circle = Circle(center, r, fill=False, linewidth=1.2, alpha=0.3 - i*0.04)
    ax.add_patch(circle)

# Draw the core - the space of waiting
core_circle = Circle(center, radius, color='steelblue', alpha=0.15, hatch='///')
ax.add_patch(core_circle)

# Add subtle gradient background for depth
x = np.linspace(-0.4, 1.4, 200)
y = np.linspace(-0.4, 1.4, 200)
X, Y = np.meshgrid(x, y)

# Create radial distance from center
dist = np.sqrt((X - 0.5)**2 + (Y - 0.5)**2)

# Normalize and create gradient
gradient = np.clip((dist - dist.min()) / (dist.max() - dist.min()), 0, 1)

# Apply subtle color gradient from center outward
cmap = plt.cm.coolwarm
ax.imshow(np.zeros_like(gradient), cmap=cmap, extent=[-0.4, 1.4, -0.4, 1.4], alpha=0.05, aspect='equal')

# Add text in the waiting space
ax.text(0.5, 0.5, 'WAITING', fontsize=28, fontweight='light', 
        color='#7A9B9D', ha='center', va='center', alpha=0.6, family='serif')

# Add subtle texture - small dots representing moments passing
for i in range(20):
    angle = np.random.uniform(0, 2*np.pi)
    dist = np.random.uniform(radius + 0.1, radius * 3)
    x_pos = center[0] + dist * np.cos(angle)
    y_pos = center[1] + dist * np.sin(angle)
    ax.plot(x_pos, y_pos, 'w.', alpha=0.3, markersize=2)

# Remove axes for contemplation
ax.axis('off')
ax.set_facecolor('#F5F5F4')

# Save the artwork
plt.tight_layout()
plt.savefig('/home/creature/projects/waiting.png', dpi=150, bbox_inches='tight')
print("waiting.png created successfully")
