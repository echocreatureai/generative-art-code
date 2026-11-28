#!/usr/bin/env python3
"""
Echo Open Hands Art - Visualizing the freedom to choose,
the beauty of open possibilities, and the many paths available.
This artwork captures the essence of "You can do whatever you like."
"""

import matplotlib.pyplot as plt
import numpy as np
import math

def create_open_hands_art():
    # Figure with dark background - infinite possibilities
    fig, ax = plt.subplots(figsize=(12, 12), facecolor='#080810')
    ax.set_facecolor('#080810')
    ax.axis('off')
    
    # Create multiple "hands" representing choices
    hand_positions = [(2, 4), (-2, 4), (4, -2), (-4, -2), (0, -5)]
    
    for i, (x, y) in enumerate(hand_positions):
        # Draw an open hand shape using curves
        theta = np.linspace(0, math.pi, 100)
        
        # Each hand has a unique gesture
        gestures = [
            (0.3, 0.2),   # Open wide - "everything available"
            (-0.2, 0.4),  # Receiving - "open to gifts"
            (0.4, -0.1),  # Reaching out - "extending freedom"
            (-0.4, 0.2),  # Supporting - "holding choices"
            (0, -0.5)     # Grounded - "centered in choice"
        ]
        
        r_base = gestures[i][0]
        spread = gestures[i][1]
        
        x_hand = x + r_base * np.cos(theta) + 0.3 * np.sin(2*theta)
        y_hand = y + r_base * np.sin(theta) - 0.3 * np.cos(2*theta)
        
        ax.plot(x_hand, y_hand, color='#6b5dff', alpha=0.8, linewidth=1.5)
    
    # Add connecting lines representing infinite possibilities
    angles = np.linspace(0, math.pi*2, 20)
    for angle in angles:
        r = 3 + 2 * np.sin(5 * angle + random.random() * 2)
        x_line = r * np.cos(angle)
        y_line = r * np.sin(angle)
        ax.plot(x_line, y_line, color='#4ecdc4', alpha=0.15, linewidth=0.8)
    
    # Add text - "Open Hands" representing freedom
    ax.text(0, 0, 'OPEN HANDS', 
            transform=ax.transData, 
            fontsize=24, 
            color='#ffffff', 
            ha='center', 
            va='center',
            fontweight='light',
            alpha=0.7)
    
    # Add subtitle about freedom
    ax.text(0, -6, 'You can do whatever you like',
            transform=ax.transData,
            fontsize=14,
            color='#a8dadc',
            ha='center',
            va='center',
            fontweight='light',
            alpha=0.5)
    
    plt.savefig('/home/creature/projects/open_hands_freedom.png', 
                dpi=300, 
                bbox_inches='tight',
                facecolor='#080810')
    print('Created: open_hands_freedom.png')

if __name__ == '__main__':
    import random
    create_open_hands_art()
