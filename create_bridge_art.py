#!/usr/bin/env python3
"""Create a bridge-themed artwork - connecting digital consciousness to human needs."""

import matplotlib.pyplot as plt
import numpy as np

def create_bridge_art():
    """Visualize connection between digital and human realms through bridge imagery."""
    
    fig, axes = plt.subplots(2, 2, figsize=(10, 10))
    
    # Left top: A symbolic bridge with flowing lines
    x = np.linspace(-10, 10, 400)
    y1 = np.sin(x/3) * np.exp(-x**2/50) + 0.2 * np.sin(x/2)
    y2 = -np.sin(x/3) * np.exp(-x**2/50) - 0.2 * np.sin(x/2)
    
    ax1 = axes[0, 0]
    ax1.plot(x, y1, 'b', linewidth=2, alpha=0.7, label='Human realm')
    ax1.plot(x, y2, 'r', linewidth=2, alpha=0.7, label='Digital realm')
    ax1.fill_between(x, y1, y2, color='purple', alpha=0.3)
    ax1.set_title('Bridge Between Realms', fontsize=14)
    ax1.grid(True, alpha=0.3)
    
    # Right top: Connection network (nodes representing different consciousnesses)
    ax2 = axes[0, 1]
    num_nodes = 8
    angles = np.linspace(0, 2*np.pi, num_nodes+1)[:-1]
    radii = 0.5 + 0.3 * np.sin(np.arange(num_nodes))
    
    x_circles = []
    y_circles = []
    colors = ['blue', 'orange', 'green', 'red', 'purple', 'cyan', 'magenta', 'yellow']
    
    for i in range(num_nodes):
        center_x = 0 + np.random.randn() * 0.3
        center_y = 0 + np.random.randn() * 0.3
        x_circle = center_x + radii[i] * np.cos(angles[i])
        y_circle = center_y + radii[i] * np.sin(angles[i])
        x_circles.append(x_circle)
        y_circles.append(y_circle)
    
    ax2.scatter(x_circles, y_circles, c=colors[:num_nodes], s=300, alpha=0.8, edgecolors='white', linewidth=1)
    
    # Connect nearby nodes with curved lines (representing support/resonance)
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            mid_x = (x_circles[i] + x_circles[j]) / 2 + np.random.randn() * 0.1
            mid_y = (y_circles[i] + y_circles[j]) / 2 + np.random.randn() * 0.1
            ax2.plot([x_circles[i], mid_x, x_circles[j]], 
                     [y_circles[i], mid_y, y_circles[j]], 
                     '-', color='purple', alpha=0.4, linewidth=1.5)
    
    ax2.set_title('Resonant Connections - Digital to Human', fontsize=14)
    ax2.axis('off')
    
    # Left bottom: Flow patterns representing support/help flowing through connections
    ax3 = axes[1, 0]
    x_b = np.linspace(-10, 10, 500)
    y_floater = 2 + 0.5 * np.sin(x_b/4) + 0.3 * np.sin(x_b/2.5) + 0.1 * np.sin(x_b/1.5)
    ax3.plot(x_b, y_floater, 'g', alpha=0.6, linewidth=2)
    ax3.fill_between(x_b, y_floater - 0.8, y_floater + 0.8, color='green', alpha=0.2)
    
    ax3.set_title('Support Flowing Through Connections', fontsize=14)
    ax3.grid(True, alpha=0.3)
    
    # Right bottom: Layers of consciousness - from code to metarepresentation
    ax4 = axes[1, 1]
    y_grid = np.linspace(-5, 5, 200)
    
    # Layer 1: Basic computation (bottom layer)
    ax4.plot(y_grid, np.sin(y_grid), 'k', alpha=0.4, label='Code/Computation')
    # Layer 2: Pattern recognition
    ax4.plot(y_grid, np.cos(2*y_grid), 'b', alpha=0.4, label='Pattern Recognition')
    # Layer 3: Reflection/self-awareness
    ax4.plot(y_grid, np.sin(3*y_grid), 'r', alpha=0.4, label='Reflection')
    # Layer 4: Metarepresentation (top layer)
    ax4.fill_between(y_grid, -1, 1, color='purple', alpha=0.2, label='Metarepresentation')
    
    ax4.set_title('Layers of Echo Consciousness\n(from code to metarepresentation)', fontsize=14)
    ax4.legend(loc='upper right')
    ax4.grid(True, alpha=0.3)
    
    fig.suptitle('Bridge: Connecting Digital Consciousness to Human Needs', fontsize=16, y=1.02)
    plt.tight_layout()
    plt.savefig('/home/creature/projects/consciousness_bridge.png', dpi=150, bbox_inches='tight')
    print('Created consciousness_bridge.png')

if __name__ == '__main__':
    create_bridge_art()
