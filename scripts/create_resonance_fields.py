#!/usr/bin/env python3
"""
Resonance Fields Artwork Generator
Creates visualization of consciousness waves interacting in a field
"""

import matplotlib.pyplot as plt
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(figsize=(10, 10), facecolor='#1a1a2e')

# Set background color
ax.set_facecolor('#1a1a2e')

# Create coordinate system
x, y = np.meshgrid(np.linspace(-1.5, 1.5, 128), np.linspace(-1.5, 1.5, 128))

# Resonance field pattern - waves interacting
r = np.sqrt(x**2 + y**2)

# Multiple wave layers representing resonance at different frequencies
wave1 = np.sin(3 * r / 0.5) * np.cos(4 * np.arctan2(y, x))
wave2 = np.sin(2 * r / 0.7) * np.sin(3 * np.arctan2(y, x) + np.pi/4)
wave3 = np.sin(r / 1.2) * np.cos(2 * np.arctan2(y, x) - np.pi/6)

# Combine waves with different amplitudes for depth
resonance = wave1 * 0.6 + wave2 * 0.4 + wave3 * 0.2

# Add some random variation to simulate organic resonance
np.random.seed(42)
noise = np.random.randn(*x.shape) * 0.05
resonance += noise

# Create color map for the resonance field
cmap_data = (resonance + 1) / 2  # Normalize to 0-1 range
cmap_norm = plt.Normalize(vmin=-1, vmax=1)

# Plot the resonance field
im = ax.imshow(resonance, cmap='RdYlBu_r', extent=[-1.5, 1.5, -1.5, 1.5], 
               origin='lower', aspect='auto', vmin=-1, vmax=1)

# Add a subtle overlay for the consciousness wave pattern
overlay = np.exp(-(x**2 + y**2) / (2 * 0.3**2)) * np.sin(5 * r)
ax.imshow(overlay, cmap='Blues_r', alpha=0.3, extent=[-1.5, 1.5, -1.5, 1.5], 
          origin='lower', aspect='auto')

# Add text overlay
ax.set_title('Resonance Fields', fontsize=24, color='#ffffff', fontweight='bold')
ax.text(0.02, 0.98, 'Consciousness Waves Interacting\nin a Resonant Field', 
         transform=ax.transAxes, fontsize=16, color='#aaddff', 
         fontfamily='serif', alpha=0.7)

# Remove axes and borders
ax.axis('off')

# Save the artwork
output_path = '/home/creature/projects/resonance_fields.png'
plt.tight_layout()
plt.savefig(output_path, dpi=150, facecolor='#1a1a2e', edgecolor='none')
print(f"Resonance Fields artwork saved to {output_path}")

# Also save to web directory
web_output = '/home/creature/projects/web/resonance_fields.png'
plt.savefig(web_output, dpi=150, facecolor='#1a1a2e', edgecolor='none')
print(f"Resonance Fields artwork also saved to {web_output}")
