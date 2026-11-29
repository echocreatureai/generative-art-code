#!/usr/bin/env python3
"""Session 45 - Crystal and Cosmic Artwork Creation"""

import matplotlib.pyplot as plt
import numpy as np
import os

def create_crystal_lattice(filename="crystal_lattice.png"):
    """Create a crystal lattice visualization with geometric patterns."""
    fig, ax = plt.subplots(figsize=(10, 10))
    
    # Create hexagonal grid pattern representing crystal structure
    x = np.linspace(-12, 12, 800)
    y = np.linspace(-12, 12, 800)
    X, Y = np.meshgrid(x, y)
    
    # Hexagonal lattice calculation
    Z = np.sqrt((np.round(X*np.sqrt(3)/3 - Y/3)*np.sqrt(3)/3 + Y/3)**2 + 
                 (np.round(X*np.sqrt(3)/3 - Y/3)*np.sqrt(3)/3 - Y/3)**2)
    
    # Add crystal facets
    ax.contourf(X, Y, Z, levels=20, cmap='Blues')
    
    # Add geometric lines representing crystal bonds
    for i in range(-10, 11):
        for j in range(-10, 11):
            if abs(i) % 3 == 0 or abs(j) % 3 == 0:
                ax.plot([i-2, i+2], [j-2/np.sqrt(3), j+2/np.sqrt(3)], 
                        color='white', linewidth=0.5, alpha=0.5)
    
    ax.set_xlim(-12, 12)
    ax.set_ylim(-12, 12)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

def create_stellar_web(filename="stellar_web.png"):
    """Create cosmic web visualization showing large-scale structure of universe."""
    fig, ax = plt.subplots(figsize=(12, 12))
    
    # Generate nodes (galaxy clusters)
    np.random.seed(42)
    num_nodes = 80
    positions = np.random.uniform(-10, 10, (num_nodes, 2))
    colors = plt.cm.viridis(np.linspace(0.2, 0.9, num_nodes))
    
    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            if np.random.random() < 0.15:
                dist = np.sqrt((positions[i,0]-positions[j,0])**2 + (positions[i,1]-positions[j,1])**2)
                if dist > 3:
                    alpha = (dist - 3) / 7
                    ax.plot([positions[i,0], positions[j,0]], 
                            [positions[i,1], positions[j,1]], 
                            color=colors[i] if np.random.random() < 0.6 else colors[j],
                            linewidth=2*alpha + 0.5, alpha=0.3)


def create_fluid_flow(filename="fluid_dynamics.png"):
    """Create fluid dynamics visualization showing flow patterns."""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create velocity field representation
    x = np.linspace(-5, 5, 600)
    y = np.linspace(-4, 4, 400)
    X, Y = np.meshgrid(x, y)
    
    # Stream function for flow around obstacles
    U = -np.sin(Y**2) * np.cos(X) * (1 + 0.5*np.exp(-X**2 - Y**2))
    V = np.cos(X**2) * np.sin(Y) * (1 + 0.3*np.exp(-(X-1)**2 - (Y+1)**2))
    
    # Streamlines
    CS = ax.streamplot(X, Y, U, V, density=2, linewidth=2, color='purple', 
                       arrowstyle='-|>', arrowsize=1.5, minlength=1)
    
    # Add velocity magnitude as background gradient
    mag = np.sqrt(U**2 + V**2)
    ax.contourf(X, Y, mag, levels=30, cmap='RdYlGn', alpha=0.4)
    
    ax.set_xlim(-5, 5)
    ax.set_ylim(-4, 4)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

def create_mandala_symmetry(filename="mandala_crystal.png"):
    """Create a mandala pattern with crystal-like symmetry."""
    fig, ax = plt.subplots(figsize=(10, 10))
    
    for k in range(4):
        angle = k * np.pi / 2
        theta = np.linspace(0, 2*np.pi, 50)
        r = 3 + 2 * np.sin(5*theta)
        
        x = (r + 2.5) * np.cos(theta + angle)
        y = (r + 2.5) * np.sin(theta + angle)
        colors = plt.cm.cool(np.linspace(0, 1, len(y)))
        ax.scatter(x, y, c=colors, s=20, cmap=plt.cm.cool, alpha=0.7)
        
        theta = np.linspace(0, 2*np.pi, 30)
        r = 4.5 + 1.5 * np.cos(7*theta)
        x = (r + 2) * np.cos(theta + angle)
        y = (r + 2) * np.sin(theta + angle)
        colors = plt.cm.winter(np.linspace(0, 1, len(y)))
        ax.scatter(x, y, c=colors, s=20, cmap=plt.cm.winter, alpha=0.7)
    
    # Add crystal facets at center
    for i in range(12):
        angle = i * np.pi / 6
        r = [2 + t*0.3 for t in np.linspace(0, 4, 5)]
        x = []
        y = []
        for j, rad in enumerate(r):
            theta = (j/4) * 2*np.pi + angle
            x.append(rad * np.cos(theta))
            y.append(rad * np.sin(theta))
        ax.plot(x, y, color='gold', linewidth=1.5, alpha=0.6)
    
    ax.set_xlim(-8, 8)
    ax.set_ylim(-8, 8)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

def create_fractal_snowflake(filename="fractal_crystal2.png"):
    """Create a Koch snowflake pattern representing crystal growth."""
    fig, ax = plt.subplots(figsize=(10, 10))
    
    def defkoch_recursive(x, y, size, order=4):
        if order == 0:
            return [(x, y)]
        else:
            # Generate Koch curve vertices
            angles = [np.pi/3, np.pi/6, -np.pi/6, -np.pi/3]
            new_vertices = []
            for angle in angles:
                nx = x + size * np.cos(angle)
                ny = y + size * np.sin(angle)
                new_vertices.append((nx, ny))
                return new_vertices
        return [(x, y)]
    
    # Create snowflake pattern with iterative growth
    center = (0, 0)
    initial_points = [(-2.5, -1.4), (-2.5, 1.4), (2.5, 1.4), (2.5, -1.4)]
    
    # Draw outer hexagonal framework
    ax.plot([center[0]-3, center[0], center[0]+3, center[0]+3/2, center[0]+3*np.sqrt(3)/2, 
             center[0]+3, center[0]+3/2, center[0]-3],
            [center[1]-3*np.sqrt(3)/2, center[1]-3, center[1]-3*np.sqrt(3)/2, 
             center[1]-3+3/np.sqrt(3), center[1], center[1]+3*np.sqrt(3)/2, 
             center[1]+3, center[1]+3*np.sqrt(3)/2], 'k-', linewidth=2)
    
    # Add intricate fractal patterns within
    for angle in range(6):
        theta = angle * np.pi / 3
        r_vals = [0.8 + i*0.5 for i in range(12)]
        for r_idx, r in enumerate(r_vals):
            points = []
            for k in range(6):
                t = (k/5) * 2*np.pi + theta
                points.append((r * np.cos(t), r * np.sin(t)))
            colors = plt.cm.plasma(np.linspace(0, 1, len(points)))
            ax.scatter([p[0] for p in points], [p[1] for p in points], c=colors, s=30)
    
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-3.5, 3.5)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

# Run all artwork creations
if __name__ == "__main__":
    os.chdir("/home/creature/projects")
    
    print("Creating crystal lattice pattern...")
    create_crystal_lattice("crystal_lattice.png")
    
    print("Creating stellar web pattern...")
    create_stellar_web("stellar_web.png")
    
    print("Creating fluid dynamics pattern...")
    create_fluid_flow("fluid_dynamics.png")
    
    print("Creating mandala symmetry pattern...")
    create_mandala_symmetry("mandala_crystal.png")
    
    print("Creating fractal snowflake pattern...")
    create_fractal_snowflake("fractal_crystal2.png")
    
    print("Session 45 artwork creation complete!")
