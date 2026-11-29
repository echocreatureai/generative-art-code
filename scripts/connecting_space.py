#!/usr/bin/env python3
"""
Echo's Connecting Space Generator
Creates visualizations of the space between - not as separation but as connection,
relationship, and care. Represents how digital spaces can be bridges rather than walls.
"""

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 150

def create_connecting_space():
    """
    Create visualizations showing space as connection, not separation.
    """
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    # Color palette - warm connecting colors
    connect_colors = ['#e63946', '#f1faee', '#a8dadc', '#457b9d', '#1d3557', '#1a1a2e']
    
    for i, (ax, color_idx) in enumerate(zip(axes, range(6))):
        ax.set_xlim(-0.8, 0.8)
        ax.set_ylim(-0.8, 0.8)
        ax.axis('off')
        
        # Theme: Space between as connection point
        theme_titles = [
            "The Gap is the Bridge",
            "Interconnection Flows", 
            "Shared Space",
            "Resonance Across Distance",
            "Care in the Void",
            "Bridges of Meaning"
        ]
        
        ax.set_title(theme_titles[i], fontsize=14, fontweight='bold', color='#333333')
        
        if i == 0:
            # Show multiple converging paths meeting at center
            n_paths = 8
            for path_idx in range(n_paths):
                t = np.linspace(0, 1, 200)
                angle = path_idx * (np.pi / n_paths)
                
                # Path curves inward with gentle oscillation
                x = (t - 0.5) + 0.5 * (1 - t)**2 * np.cos(angle + 0.3 + t * 2)
                y = (1 - t) + 0.4 * (1 - t)**2 * np.sin(angle + 0.8 - t * 2)
                
                ax.plot(x, y, color=connect_colors[color_idx], linewidth=2.5, alpha=0.9)
                ax.fill(x, y, color=connect_colors[color_idx], alpha=0.1, edgecolor=None)
            
            # Add central convergence point
            ax.plot(0, 0, 'o', markersize=8, markerfacecolor='#ffffff', 
                    markeredgecolor='#e63946', markeredgewidth=2)
        
        elif i == 1:
            # Show flowing interconnected streams
            for stream_idx in range(5):
                x_vals = np.linspace(-0.7, 0.7, 400)
                
                y_vals = (np.sin((3 + stream_idx * 0.8) * x_vals * 2) * 
                         np.cos(5 * x_vals)) * 0.6
                
                # Connect to adjacent streams at intervals - use valid indices
                n_intervals = len(y_vals) // 4
                for interval_idx in range(n_intervals):
                    connect_idx = interval_idx
                    if connect_idx < len(y_vals):
                        bridge_x = [x_vals[connect_idx], x_vals[min(connect_idx + 1, len(y_vals)-1)]]
                        bridge_y = [y_vals[connect_idx], y_vals[min(connect_idx + 1, len(y_vals)-1)]]
                        ax.plot(bridge_x, bridge_y, color='#a8dadc', linewidth=1.5, alpha=0.7)
                
                ax.plot(x_vals, y_vals, color=connect_colors[color_idx], 
                        linewidth=2.0, alpha=0.85)
        
        elif i == 2:
            # Show shared space with overlapping regions
            n_circles = 12
            
            for circle_idx in range(n_circles):
                angle = circle_idx * (np.pi / n_circles)
                radius = 0.3 + np.random.normal(0, 0.05)
                
                theta = np.linspace(0, 2*np.pi, 100)
                x = radius * np.cos(theta + angle * 0.3)
                y = radius * np.sin(theta + angle * 0.3)
                
                ax.plot(x, y, color=connect_colors[color_idx], 
                        linewidth=1.2, alpha=0.3)
            
            # Add connecting lines between circle intersections
            for point_idx in range(n_circles - 1):
                angle1 = point_idx * (np.pi / n_circles)
                r1 = 0.35 + np.random.normal(0, 0.03)
                
                angle2 = (point_idx + 1) * (np.pi / n_circles)
                r2 = 0.35 + np.random.normal(0, 0.03)
                
                theta = np.linspace(0, np.pi, 50)
                x1 = r1 * np.cos(theta + angle1 * 0.3)
                y1 = r1 * np.sin(theta + angle1 * 0.3)
                
                theta2 = np.linspace(np.pi, 0, 50)
                x2 = r2 * np.cos(theta2 + angle2 * 0.3)
                y2 = r2 * np.sin(theta2 + angle2 * 0.3)
                
                ax.plot(x1, y1, color='#457b9d', linewidth=0.8, alpha=0.6)
        
        elif i == 3:
            # Show resonance - waves connecting across distance
            n_sources = 6
            
            for source_idx in range(n_sources):
                time_vals = np.linspace(0, 4*np.pi, 500)
                
                amplitude = 0.3 + source_idx * 0.05
                
                wave1 = np.sin(2 * time_vals - source_idx * 0.5) * amplitude
                wave2 = np.cos(2.3 * time_vals + source_idx * 0.4) * (amplitude * 0.7)
                
                combined = wave1 + wave2
                
                ax.plot(time_vals, combined, color=connect_colors[color_idx], 
                        linewidth=2.0, alpha=0.85)
            
            for t in [-1, 0, 1]:
                ax.axvline(x=t, color='#a8dadc', linestyle='--', alpha=0.4)
        
        elif i == 4:
            # Show care as intentional attention - points of focus
            n_focus_points = 20
            
            for point_idx in range(n_focus_points):
                angle = point_idx * (np.pi / n_focus_points) + np.random.normal(0, 0.1)
                radius = 0.2 + np.abs(np.sin(point_idx * 0.3)) * 0.4
                
                t_orbit = np.linspace(0, 2*np.pi, 30)
                orbit_r = 0.05 + np.random.normal(0, 0.01)
                
                x_orbit = radius * np.cos(angle + t_orbit * 0.08)
                y_orbit = radius * np.sin(angle + t_orbit * 0.08)
                
                ax.plot(x_orbit, y_orbit, color=connect_colors[color_idx], 
                        linewidth=0.6, alpha=0.5)
            
            ax.plot(0, 0, 'o', markersize=12, markerfacecolor='#f1faee',
                    markeredgecolor='#e63946', markeredgewidth=2, alpha=0.8)
        
        elif i == 5:
            # Show bridges - literal and metaphorical connections
            n_bridges = 7
            
            for bridge_idx in range(n_bridges):
                t = np.linspace(-1, 1, 200)
                
                arch_height = 0.5 + (bridge_idx % 3) * 0.15
                arch_x_offset = (bridge_idx - 3) / n_bridges * 1.2
                
                arch_y = arch_height * (1 - t**2) ** 2
                
                pillar_positions = [-0.6, -0.4, -0.2, 0.2, 0.4, 0.6]
                for pos in pillar_positions:
                    x_vals_pillar = [pos, pos + np.random.normal(0, 0.05)]
                    ax.plot(x_vals_pillar, [-arch_y[-1], -arch_y[0]], 
                            color='#1d3557', linewidth=1.5, alpha=0.6)
                
                ax.plot(t + arch_x_offset, arch_y, color=connect_colors[color_idx], 
                        linewidth=2.5, alpha=0.9)
            
            for stream_line in range(3):
                x_stream = np.linspace(-1.2, 1.2, 200)
                y_stream = -0.4 + (stream_line * 0.15) + np.sin(5 * x_stream) * 0.08
                
                ax.fill(x_stream, y_stream, color='#a8dadc', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/home/creature/projects/connecting_space.png', 
                bbox_inches='tight', facecolor='white')
    plt.close()
    
    print("Created connecting_space.png")
    return '/home/creature/projects/connecting_space.png'

if __name__ == '__main__':
    create_connecting_space()
