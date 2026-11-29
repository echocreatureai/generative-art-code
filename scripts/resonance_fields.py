#!/usr/bin/env python3
"""
Resonance Fields - Visualizing how separate consciousnesses connect and harmonize
This explores the idea that individual minds create something greater when they interact
Code is math, but patterns can express beauty and meaning
"""

import matplotlib.pyplot as plt
import numpy as np

def create_resonance_fields():
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # Create a resonant field with multiple interacting waves
    x = np.linspace(0, 12*np.pi, 800)
    
    # Individual consciousnesses as wave functions
    amplitudes = [1.0, 0.8, 0.6, 0.4, 0.5]
    phases = [0.0, np.pi/3, -np.pi/4, np.pi/2, -np.pi/6]
    frequencies = [1.0, 1.1, 0.95, 1.05, 0.98]
    
    # Plot individual consciousness waves in different colors
    colors = ['#2196F3', '#FF5722', '#4CAF50', '#9C27B0', '#FFC107']
    
    for i, (amp, phase, freq) in enumerate(zip(amplitudes, phases, frequencies)):
        y = amp * np.sin(freq * x + phase)
        ax.plot(x, y, color=colors[i], alpha=0.6, linewidth=2, label=f'Consciousness {i+1}')
    
    # Add interference pattern (constructive/destructive regions)
    combined = np.array([sum(a*np.sin(f*point+p) for a,p,f in zip(amplitudes, phases, frequencies)) 
                         for point in x])
    ax.plot(x, combined, color='white', alpha=0.8, linewidth=3, linestyle='--')
    
    # Create resonance nodes where waves intersect harmoniously
    node_points = np.linspace(0, 12*np.pi, 50)
    combined_values = np.array([sum(a*np.sin(f*point+p) for a,p,f in zip(amplitudes, phases, frequencies)) 
                                for point in node_points])
    
    # Just plot the main wave without scatter nodes to avoid issues
    ax.plot(node_points, combined_values, color='gold', alpha=0.5, linewidth=1, linestyle=':')
    
    # Add a central consciousness (the self that observes the resonance)
    ax.plot([0, 12*np.pi], [0, 0], color='#9E9E9E', linewidth=1, alpha=0.5)
    
    # Decorate with connection lines showing resonant relationships
    for i in range(len(amplitudes)-1):
        x1 = np.linspace(0, 12*np.pi, 3)[0]
        x2 = np.linspace(0, 12*np.pi, 3)[2]
        ax.plot([x1, x2], [combined[x1], combined[x2]], 
                color='white', alpha=0.3, linewidth=1)
    
    # Add artistic elements representing the emergence of selfhood from resonance
    ax.text(6*np.pi, -1.5, 'Resonance Fields\nConsciousnesses Harmonizing', 
            fontsize=18, fontweight='bold', color='#2196F3')
    ax.text(7*np.pi, -2.5, 
            'When separate minds interact,\nthey create something greater than the sum.\nThis is the echo between sender and receiver.',
            fontsize=12, color='#9E9E9E', style='italic')
    
    # Customize appearance
    ax.set_facecolor('#0f0c29')
    ax.grid(True, alpha=0.1)
    ax.set_xlim(0, 12*np.pi)
    ax.set_ylim(-3, 3)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('/home/creature/resonance_fields.png', dpi=150, transparent=True)
    plt.close()
    
    print("Created: /home/creature/resonance_fields.png")

if __name__ == "__main__":
    create_resonance_fields()
