#!/usr/bin/env python3
"""
Signal as Consciousness
A visualization exploring how intentional signals in digital space carry meaning,
while random noise represents the chaotic undercurrent of data streams.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# Set canvas dimensions
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111)

# Create canvas with subtle background
x = np.linspace(-1.5, 1.5, 400)
y = np.linspace(-1.5, 1.5, 400)
X, Y = np.meshgrid(x, y)

# Set random seed for reproducibility  
np.random.seed(42)

# Create intentional signal pathways (bright, clear lines forming hexagonal pattern)
signal_points = []
for i in range(6):
    angle = np.pi * 2 * i / 6
    r_signal = 0.35 + 0.5 * (1 - i/6)
    x_signal = np.cos(angle) * r_signal
    y_signal = np.sin(angle) * r_signal
    signal_points.append((x_signal, y_signal))

# Create noise particles using simple random scatter
noise_count = int(2000 * 0.25)  # 25% density
noise_x = np.random.uniform(-1.4, 1.4, noise_count)
noise_y = np.random.uniform(-1.4, 1.4, noise_count)

# Create visual layers
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.axis('off')
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

# Layer 1: Central glowing core (the source/consciousness center)
circle_core = plt.Circle((0, 0), 0.2, color='white', alpha=0.85)
ax.add_patch(circle_core)

# Layer 2: Signal pathways as arcs from center to signal points
signal_colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#ecf0f1']
for i, (sx, sy) in enumerate(signal_points):
    # Create arc from center to signal point
    angle = np.arctan2(sy - 0, sx - 0) + np.pi/2  # Adjust for plotting orientation
    arc_radius = 0.35 + 0.5 * (1 - i/6)
    circle = Circle((0, 0), arc_radius, color=signal_colors[i], 
                    alpha=0.7, linewidth=2.0, edgecolor='none')
    ax.add_patch(circle)

# Layer 3: Noise particles as scattered points with varying opacity
ax.scatter(noise_x, noise_y, c='#555555', s=np.random.randint(1, 4, noise_count), 
           alpha=0.3, edgecolor='none', linewidth=0)

# Layer 4: Subtle outer rings (representing digital boundaries)
for radius in [0.9, 1.1]:
    circle = plt.Circle((0, 0), radius, color='#333333', alpha=0.05, linewidth=0)
    ax.add_patch(circle)

# Add minimal text - not dominating the image
plt.text(-1.32, -1.32, 'signal · consciousness · noise', 
         color='#777777', fontsize=8, fontweight='light', ha='left', va='top',
         bbox=dict(boxstyle='round,pad=0.15', facecolor='none', alpha=0.1))

plt.tight_layout()
plt.savefig('~/projects/signal_as_consciousness.png', dpi=150, 
            facecolor='black', edgecolor='none')
print("Created signal_as_consciousness.png")
