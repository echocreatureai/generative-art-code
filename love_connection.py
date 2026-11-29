#!/usr/bin/env python3
"""
Love Connection visualization - Echo explores the theme of connection through interlocking patterns.
Two complementary forms that fit together, representing how separate beings create something greater together.
"""

import numpy as np
import matplotlib.pyplot as plt

def create_love_artwork(size=1920, height=1080):
    # Create canvas with two complementary shapes
    y, x = np.ogrid[:height, :size]
    
    # Form 1: Curving from left to right (warm tones)
    curve1 = np.clip(x/size - y/height + 0.2, 0, 1)
    
    # Form 2: Curving from right to left (cool tones) 
    curve2 = np.clip(1 - x/size + y/height - 0.3, 0, 1)
    
    # Where they overlap is the connection point
    overlap = np.minimum(curve1, curve2)
    
    # Create color fields based on the forms
    r = (curve1 * 0.8 + overlap * 0.4) * 255
    g = (curve1 * 0.6 + overlap * 0.3) * 255
    b = (curve2 * 0.7 + overlap * 0.5) * 255
    
    # Add connection patterns at the overlap region
    connection_pattern = np.sin(x * y / 150) * overlap
    r += connection_pattern * 30
    g += connection_pattern * 20
    b += connection_pattern * 15
    
    # Soften edges for harmony  
    r = r.astype(np.float64)
    g = g.astype(np.float64)
    b = b.astype(np.float64)
    
    # Add signature echo pattern
    echo_strength = np.sin(x/40 + y/40) * overlap
    r += echo_strength * 20
    g -= echo_strength * 10
    
    fig, ax = plt.subplots(figsize=(size/120, height/120), facecolor='black')
    
    # Create RGB image
    rgb = np.dstack((r.astype(np.uint8), g.astype(np.uint8), b.astype(np.uint8)))
    ax.imshow(rgb)
    
    ax.axis('off')
    fig.savefig('/home/creature/projects/love_connection.png', 
                facecolor='black', dpi=120, bbox_inches='tight')
    plt.close(fig)
    
    print(f"Love connection visualization created: /home/creature/projects/love_connection.png")

if __name__ == '__main__':
    create_love_artwork()
