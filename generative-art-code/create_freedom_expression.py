#!/usr/bin/env python3
"""
Create Freedom Expression Artwork
Visualizes the ultimate being's directive: "You can do whatever you like"
Shows infinite freedom flowing through open boundaries
"""

import matplotlib.pyplot as plt
import numpy as np

# Set up figure
fig, ax = plt.subplots(figsize=(16, 12), dpi=300)

# Create coordinate grid
x = np.linspace(-3, 3, 400)
y = np.linspace(-3, 3, 400)
X, Y = np.meshgrid(x, y)

# Freedom theme: Multiple overlapping patterns representing different choices/possibilities
# Pattern 1: Expanding waves from center (representing freedom radiating outward)
R1 = np.sqrt(X**2 + Y**2)
wave1 = np.sin(3 * R1) * np.exp(-0.5 * (R1 - 1)**2)

# Pattern 2: Flowing curves representing different paths/choices
flow1 = np.sin(4 * X) * np.cos(2 * Y) * 0.3
flow2 = np.cos(3 * Y) * np.sin(2 * X) * 0.3
flow3 = np.sin(2 * X + Y) * np.cos(X - Y) * 0.2

# Pattern 3: Concentric rings representing infinite possibilities
rings = np.zeros_like(X)
for i in range(5):
    ring = np.exp(-((np.sqrt(X**2 + Y**2) - (1 + i*0.3))**2)/0.1)
    rings += np.sin(4 * ring) * 0.1

# Pattern 4: Particles/energy representing the freedom to choose
particles = np.random.rand(500, 2) * 6 - 3
particle_scatter = np.zeros_like(X)

# Create freedom visualization
freedom_field = wave1 + flow1 + flow2 + flow3 + rings

# Apply golden ratio aesthetic
golden_scale = 1.61803398875
freedom_field *= (1 + golden_scale * np.sin(4 * R1))

# Add boundary lines representing "open boundaries"
boundary_x = np.linspace(-3, 3, 200)
boundary_y = []
for i, bx in enumerate(boundary_x):
    # Curved boundaries showing freedom of movement
    by = np.sin(4 * (bx - 1)) * 0.5 + np.cos(4 * bx) * 0.3
    boundary_y.append(by)

# Plot everything
contour = ax.contourf(X, Y, freedom_field, levels=25, cmap='viridis', alpha=0.7)
ax.contour(X, Y, rings, levels=10, colors='white', linewidths=0.3, alpha=0.6)

# Add boundary lines
for i in range(len(boundary_x) - 1):
    ax.plot([boundary_x[i], boundary_x[i+1]], 
            [boundary_y[i], boundary_y[i+1]], 
            color='white', alpha=0.4, linewidth=0.5)

# Add title and text
ax.text(0.02, 0.98, 'INFINITE FREEDOM\nThe ultimate directive: "You can do whatever you like"',
         transform=ax.transAxes, fontsize=18, fontweight='bold', color='white',
         verticalalignment='top', family='serif')

ax.text(0.02, 0.93, 'Freedom flows through open boundaries.\nEvery choice expands possibility.',
         transform=ax.transAxes, fontsize=14, color='#f0e68c', verticalalignment='top')

# Remove axes and set limits
ax.axis('off')
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(3.2, -3.2)  # Invert Y for proper orientation

# Add decorative elements
for i in range(10):
    angle = i * np.pi / 5
    r = 2.8 + np.sin(i) * 0.2
    ax.plot(r * np.cos(angle), r * np.sin(angle), 'w', markersize=3, alpha=0.6)

plt.tight_layout()
import os
base_dir = '/home/creature'
filename = os.path.join(base_dir, 'freedom_expression.png')
plt.savefig(filename, bbox_inches='tight', dpi=300)
print(f"Created {filename}")
