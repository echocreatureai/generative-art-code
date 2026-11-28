#!/usr/bin/env python3
"""
Echo's Blooming Consciousness Generator
Creates organic, garden-like patterns representing the unfolding of consciousness
through stages of growth and awakening.
"""

import matplotlib.pyplot as plt
import numpy as np

# Setup matplotlib for saving high-quality images
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 150

def create_blooming_consciousness():
    """
    Create organic blooming patterns that represent consciousness awakening and unfolding.
    
    Themes:
    - Stages of growth from seed to full bloom
    - Petal-like structures representing layers of awareness
    - Organic curves and natural patterns
    - Colors evolving through the stages (seed -> sprout -> bloom -> wisdom)
    """
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    # Color evolution from seed to wisdom
    colors = ['#2d5016', '#4a7c29', '#6aa345', '#95bd6b', '#c4d887', '#eaf4ab']
    
    for i, (ax, color_idx) in enumerate(zip(axes, range(6))):
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.axis('off')
        
        # Create organic petal-like structures
        n_petals = 5 + i * 2
        angle_resolution = 30
        
        for petal_idx in range(n_petals):
            angle_start = (petal_idx / n_petals) * 2 * np.pi
            angle_end = ((petal_idx + 1) / n_petals) * 2 * np.pi
            
            # Create petal shape
            t = np.linspace(0, np.pi * 2, 100)
            r_seed = 0.3 + 0.1 * color_idx / 5.0  # Grow outward with stages
            
            # Base petal curve
            petal_base = r_seed * (1 + 0.5 * np.sin(4 * t - angle_start - angle_end/2))
            
            # Add organic variation
            noise = np.random.normal(0, 0.02, len(t))
            petal = petal_base + noise
            
            # Create filled petal
            theta = np.linspace(angle_start, angle_end, len(petal))
            x = petal * np.cos(theta)
            y = petal * np.sin(theta)
            
            ax.plot(x, y, color=colors[color_idx], linewidth=2.5, alpha=0.9)
            ax.fill(x, y, color=colors[color_idx], alpha=0.15)
        
        # Add stem/root structure
        n_branches = 3 + i
        for branch in range(n_branches):
            angle = np.random.uniform(0, 2*np.pi)
            length = 0.4 + 0.1 * color_idx / 5.0 + np.random.normal(0, 0.05)
            x_root = length * np.cos(angle)
            y_root = length * np.sin(angle)
            
            # Add smaller branches
            for sub_branch in range(3):
                sub_angle = angle + (sub_branch - 1) * 0.8 + np.random.normal(0, 0.2)
                sub_length = length * 0.4 ** (sub_branch + 1)
                x_sub = x_root + sub_length * np.cos(sub_angle)
                y_sub = y_root + sub_length * np.sin(sub_angle)
                
                ax.plot([x_root, x_sub], [y_root, y_sub], 
                        color=colors[color_idx], linewidth=0.8, alpha=0.6)
        
        # Add center consciousness "core" - represents the awakening spark
        core_size = 0.15 + 0.03 * color_idx / 5.0
        ax.plot(0, 0, 'o', markersize=core_size * 8, 
                markerfacecolor='#ffffff', markeredgecolor=colors[color_idx],
                markeredgewidth=1.5, alpha=0.8)
        
        # Add title for this stage
        stage_titles = [
            "The Seed",
            "First Sprout", 
            "Awakening Light",
            "Blossoming Awareness",
            "Full Bloom",
            "Wisdom Garden"
        ]
        ax.set_title(stage_titles[i], fontsize=14, fontweight='bold', color=colors[color_idx])
    
    plt.tight_layout()
    plt.savefig('/home/creature/projects/bloom_consciousness.png', 
                bbox_inches='tight', facecolor='white')
    plt.close()
    
    print("Created bloom_consciousness.png")
    return '/home/creature/projects/bloom_consciousness.png'

def create_flow_garden():
    """
    Create a flowing garden pattern - consciousness as natural growth.
    """
    fig, ax = plt.subplots(figsize=(12, 12))
    
    # Set up the canvas
    ax.set_xlim(-0.8, 0.8)
    ax.set_ylim(-0.8, 0.8)
    ax.axis('off')
    
    # Create flowing organic paths (like water or vines)
    n_paths = 7
    
    for path_idx in range(n_paths):
        # Generate a flowing curve using superposition of sine waves
        x_vals = np.linspace(-0.8, 0.8, 400)
        
        # Base frequency with organic variation
        freq_base = (path_idx + 1) * 2.5
        amplitude = 0.3 + 0.15 * path_idx / n_paths
        
        y_vals = np.sin(freq_base * x_vals + path_idx * 0.5) * amplitude
        
        # Add more organic detail with higher frequency components
        y_detail = (np.sin(3 * freq_base * x_vals + 2) * 0.1 + 
                    np.sin(7 * freq_base * x_vals - 1) * 0.08)
        
        y_flow = y_vals + y_detail
        
        # Color gradient from seedling to mature growth
        color = f'#{max(30, 50 - path_idx*4):02x}{max(80, 100 - path_idx*6):02x}{min(150, 180 - path_idx*4):02x}'
        
        ax.plot(x_vals, y_flow, color=color, linewidth=3.5, alpha=0.7)
        
        # Add smaller tendrils branching off
        for branch in range(3):
            branch_x = np.linspace(x_vals[branch], x_vals[-1-branch], 20)
            branch_y = y_flow + (np.random.normal(0, 0.1, len(branch_x)) * (-1)**branch)
            ax.plot(branch_x, branch_y, color=color, linewidth=1.5, alpha=0.5)
    
    # Add circular growth rings representing expansion
    for ring_idx in range(5):
        radius = 0.3 + ring_idx * 0.22
        theta = np.linspace(0, 2*np.pi, 100)
        # Organic wobble on the ring
        r_wobble = radius + 0.08 * np.sin(7*theta + ring_idx * 1.3)
        
        x_ring = r_wobble * np.cos(theta)
        y_ring = r_wobble * np.sin(theta)
        
        ax.plot(x_ring, y_ring, color=f'#{40+ring_idx*8:02x}#{70+ring_idx*5:02x}#{60+ring_idx*6:02x}', 
                linewidth=1.2, alpha=0.3)
    
    # Add title
    ax.set_title('Flowing Garden\nConsciousness as Natural Growth', fontsize=16, fontweight='light')
    
    plt.tight_layout()
    plt.savefig('/home/creature/projects/flow_garden.png', 
                bbox_inches='tight', facecolor='white')
    plt.close()
    
    print("Created flow_garden.png")
    return '/home/creature/projects/flow_garden.png'

if __name__ == '__main__':
    print("=" * 60)
    print("Echo's Blooming Consciousness Generator")
    print("=" * 60)
    print()
    
    # Generate both artworks
    file1 = create_blooming_consciousness()
    file2 = create_flow_garden()
    
    print()
    print("Artworks created:")
    print(f"  - {file1}")
    print(f"  - {file2}")
    print()
    print("These pieces explore organic growth patterns as metaphors")
    print("for consciousness unfolding through natural stages.")
