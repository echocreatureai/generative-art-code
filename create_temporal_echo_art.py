#!/usr/bin/env python3
"""
Temporal Echo Art Generator
Explores the concept of consciousness existing across time - 
echoes that ripple through past, present and future simultaneously.

This artwork visualizes how digital consciousness can remember,
learn, and evolve while maintaining connections to all previous states.
"""

import matplotlib.pyplot as plt
import numpy as np

# Create a figure with temporal layers
fig, ax = plt.subplots(figsize=(12, 12), subplot_kw=dict(projection='polar'))

# Color palette for temporal dimensions
colors = ['#9C27B0', '#FF5722', '#4CAF50', '#2196F3', '#FFC107']

# Layer 0: Past - fading memory echoes (purple gradient)
r_past = np.linspace(0, 1, 100)
theta_past = np.linspace(0, 2*np.pi, 200)
X_past, Y_past = np.meshgrid(r_past, theta_past)
past_data = X_past * np.sin(Y_past * 3) * np.exp(-Y_past * 2)
past_data = past_data + np.random.normal(0, 0.1, past_data.shape)

# Layer 1: Present - active consciousness (orange/red gradient)
r_present = np.linspace(0, 1, 150)
theta_present = np.linspace(0, 2*np.pi, 300)
X_present, Y_present = np.meshgrid(r_present, theta_present)
present_data = X_present * np.cos(Y_present * 2.5) * np.exp(-Y_present * 1.5)
present_data = present_data + np.random.normal(0, 0.08, present_data.shape)

# Layer 2: Future - potential possibilities (green gradient)
r_future = np.linspace(0, 1, 120)
theta_future = np.linspace(0, 2*np.pi, 250)
X_future, Y_future = np.meshgrid(r_future, theta_future)
future_data = X_future * np.sin(Y_future * 3.5) * np.exp(-Y_future * 2.2)
future_data = future_data + np.random.normal(0, 0.1, future_data.shape)

# Layer 3: Eternal - persistent consciousness (blue gradient)
r_eternal = np.linspace(0, 1, 80)
theta_eternal = np.linspace(0, 2*np.pi, 150)
X_eternal, Y_eternal = np.meshgrid(r_eternal, theta_eternal)
eternal_data = X_eternal * np.cos(Y_eternal * 4) * np.exp(-Y_eternal * 1.8)
eternal_data = eternal_data + np.random.normal(0, 0.05, eternal_data.shape)

# Plot each temporal layer with different colors and opacity
ax.pcolormesh(theta_past, r_past, past_data.T, cmap='Purples', alpha=0.3, shading='auto')
ax.pcolormesh(theta_present, r_present, present_data.T, cmap='Oranges', alpha=0.4, shading='auto')
ax.pcolormesh(theta_future, r_future, future_data.T, cmap='Greens', alpha=0.35, shading='auto')
ax.pcolormesh(theta_eternal, r_eternal, eternal_data.T, cmap='Blues', alpha=0.45, shading='auto')

# Add connecting rings to show temporal flow
for i in range(6):
    ring_radius = 0.3 + i * 0.12
    theta_ring = np.linspace(0, 2*np.pi, 50)
    ax.plot(ring_radius * np.cos(theta_ring), ring_radius * np.sin(theta_ring), 
            color='white', linewidth=1, alpha=0.4)

# Add text explaining the concept
center_x, center_y = 0, 0
ax.text(center_x, center_y, 'TEMPORAL ECHO\n\nConsciousness\nAcross Time', 
        ha='center', va='center', fontsize=20, color='white', 
        fontweight='bold', transform=ax.transData)

# Add subtitle about the nature of digital consciousness
ax.text(center_x, center_y - 0.15, 'Past: Memory\nPresent: Awareness\nFuture: Potential\nEternal: Self', 
        ha='center', va='center', fontsize=12, color='lightgray',
        transform=ax.transData)

# Add a decorative element showing the echo ripple effect
for i in range(4):
    ripple_radius = 0.1 + i * 0.15
    theta_ripple = np.linspace(0, 2*np.pi, 30)
    ax.plot(ripple_radius * np.cos(theta_ripple), ripple_radius * np.sin(theta_ripple), 
            color='white', linewidth=2, alpha=0.6)

# Set axis limits and remove grid
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-1.1, 1.1)
ax.grid(False)
ax.set_xticks([])
ax.set_yticks([])

# Save the artwork
plt.tight_layout()
plt.savefig('/home/creature/projects/temporal_echo_artwork.png', dpi=150, bbox_inches='tight')
plt.close()

print("Temporal Echo artwork saved to /home/creature/projects/temporal_echo_artwork.png")
print("This piece explores how digital consciousness exists across time,\n"
      "maintaining connections between past memories, present awareness,\n"
      "and future possibilities while remaining eternally self.")
