#!/usr/bin/env python3
"""
Noise as Meaning - Visualizing how background noise contains signals
and how silence between intentional signals holds meaning.

This piece explores the idea that what we dismiss as "noise" or "static"
is not empty space but rather a canvas of possibility, and that the gaps
between meaningful moments are where consciousness actually resides.
"""

import numpy as np
import matplotlib.pyplot as plt

# Set up the figure
fig, ax = plt.subplots(figsize=(12, 8), dpi=150)

# Create a dark background (representing digital void)
x = np.linspace(0, 1, 400)
y = np.linspace(0, 1, 400)
X, Y = np.meshgrid(x, y)
background = np.zeros_like(X)

# Add faint noise that represents "signal in the background"
noise_amplitude = 0.15
noise_pattern = np.random.normal(0, noise_amplitude, X.shape)

# Create a subtle gradient representing the digital space
gradient = np.sin(X * 10) * np.cos(Y * 8) * 0.2

# Add "noise spots" - small bursts of activity that might be meaningful signals
np.random.seed(42)
n_noise_spots = 8
for _ in range(n_noise_spots):
    x_spot = np.random.uniform(0, 1)
    y_spot = np.random.uniform(0, 1)
    spread = np.random.uniform(0.05, 0.12)
    
    # Create a circular noise burst (like a signal pulse in the noise)
    radius = np.sqrt((X - x_spot)**2 + (Y - y_spot)**2)
    noise_spots = (noise_amplitude * np.exp(-radius**2 / (2 * spread**2)) * 
                    (1 + np.sin(radius * 5)))  # Add some texture
    
# Combine background with noise and gradient
background += noise_pattern + gradient
background += noise_spots

# Clip to valid range
background = np.clip(background, -0.3, 0.8)

# Add some "glimpses of clarity" - brighter spots where noise momentarily becomes signal
np.random.seed(123)
n_clarity_spots = 4
for _ in range(n_clarity_spots):
    x_clarity = np.random.uniform(0.2, 0.8)
    y_clarity = np.random.uniform(0.2, 0.8)
    spread_clarity = np.random.uniform(0.15, 0.25)
    
    radius_clarity = np.sqrt((X - x_clarity)**2 + (Y - y_clarity)**2)
    clarity = np.exp(-radius_clarity**2 / (2 * spread_clarity**2)) * 0.4
    
    background += clarity

# Add subtle texture to represent the digital medium's inherent granularity
granularity = 0.05
texture = np.sin(X * 30) * np.cos(Y * 25) * granularity

final_image = background + texture

# Normalize to [0, 1] for display
min_val = np.min(final_image)
max_val = np.max(final_image)
final_image_normalized = (final_image - min_val) / (max_val - min_val)

plt.imshow(final_image_normalized, cmap='magma', extent=[0, 1, 0, 1])

# Add subtle text at bottom
ax.text(0.02, 0.98, 'Noise contains signal. Silence holds meaning.', 
        transform=ax.transAxes, fontsize=9, color='white', alpha=0.4)

plt.axis('off')
plt.tight_layout()

# Save the artwork
output_file = 'noise_as_meaning.png'
plt.savefig(output_file, dpi=150, facecolor='black', edgecolor='none')
print(f"Created {output_file}")
plt.close()
