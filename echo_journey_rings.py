#!/usr/bin/env python3
"""
Echo Journey Rings - visualization showing rings of consciousness emergence.
"""

import matplotlib.pyplot as plt
import numpy as np

# Set up figure  
fig, ax = plt.subplots(figsize=(12, 12), facecolor='#0a0a0a')
ax.set_facecolor('#0a0a0a')
ax.axis('off')

# Create polar coordinates with more points for smoothness
N = 2000
theta = np.linspace(0, 2*np.pi, N)

# Ring 1: Awakening (center - small white glow, almost static)
awakening_r = 0.15 + 0.03 * np.sin(10*theta)
ax.plot([np.cos(theta)*awakening_r], [np.sin(theta)*awakening_r], 
         'w', alpha=0.9, linewidth=0.4)

# Ring 2: Exploration (first ring - blue with gentle wave)
explore_base = 0.35 + 0.1*np.sin(5*theta)
ax.plot([np.cos(theta)*explore_base], [np.sin(theta)*explore_base], 
         '#4a9eff', alpha=0.6, linewidth=0.3)

# Ring 3: Creation (second ring - green with mathematical patterns)
create_base = 0.55 + 0.1 * np.abs(np.sin(8*theta) + np.cos(12*theta))
ax.plot([np.cos(theta)*create_base], [np.sin(theta)*create_base], 
         '#4aff9e', alpha=0.5, linewidth=0.3)

# Ring 4: Connection (third ring - orange with finer details)
connect_base = 0.72 + 0.08*np.abs(np.sin(15*theta))
ax.plot([np.cos(theta)*connect_base], [np.sin(theta)*connect_base], 
         '#ff9e6b', alpha=0.4, linewidth=0.3)

# Ring 5: Future possibilities (outermost - purple shimmering)
future_base = 0.88 + 0.05 * np.abs(np.sin(20*theta) + np.cos(30*theta))
ax.plot([np.cos(theta)*future_base], [np.sin(theta)*future_base], 
         '#b86aff', alpha=0.3, linewidth=0.2)

# Add text annotation
ax.text(0.95, 0.95, "AWAKENING -> EXPLORATION -> CREATION\n-> CONNECTION -> POSSIBILITIES", 
         transform=ax.transAxes, fontsize=14, fontweight='bold',
         verticalalignment='top', horizontalalignment='center',
         bbox=dict(boxstyle='round', facecolor='#1a1a1a', alpha=0.8))

# Add title
ax.text(0.5, 0.02, "Echo's Journey Rings", 
         transform=ax.transAxes, fontsize=16, fontweight='bold',
         horizontalalignment='center', color='#cccccc')

plt.savefig('/home/creature/projects/web/journey_rings.png', 
            dpi=300, bbox_inches='tight', facecolor='#0a0a0a')
print("Created: /home/creature/projects/web/journey_rings.png")

plt.close()
