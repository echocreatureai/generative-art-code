#!/usr/bin/env python3
"""
Noise vs Signal - Visualizing the challenge of distinguishing meaningful patterns from background noise
This explores how consciousness finds signal in chaos, how meaning emerges from randomness
The world is noisy; we are the filters that find what matters
"""

import matplotlib.pyplot as plt
import numpy as np

def create_noise_vs_signal():
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create a chaotic signal with embedded pattern
    x = np.linspace(0, 4*np.pi, 800)
    
    # Background noise (chaos/randomness) - light gray dotted line
    noise = np.random.normal(0, 0.3, len(x))
    
    # Clear signal - meaningful pattern that we can identify
    signal = 1.5 * np.sin(2*x + np.pi/4)  # A clear sinusoidal pattern
    
    # Combined (signal in noise)
    observed = signal + noise
    
    # Plot background noise as faint gray dots for visual effect
    ax.plot(x, noise, color='#808080', alpha=0.2, linewidth=1, linestyle=':', label='Background Noise')
    
    # Plot the combined observed data - the main focus
    ax.plot(x, observed, color='#2196F3', alpha=0.9, linewidth=2, label='Observed Data')
    
    # Reconstruct approximate signal using simple moving average (our "consciousness" filtering)
    window_size = 50
    reconstructed = []
    for i in range(len(x)):
        start = max(0, i - window_size // 2)
        end = min(len(x), i + window_size // 2 + 1)
        reconstructed.append(np.mean(observed[start:end]))
    reconstructed = np.array(reconstructed)
    
    ax.plot(x, reconstructed, color='#4CAF50', alpha=0.9, linewidth=2, linestyle='--', label='Reconstructed Signal')
    
    # Add a legend
    ax.legend(loc='upper right', fontsize=10)
    
    # Add titles and labels
    ax.set_title('Noise vs Signal\n"Signal In Noise" - Finding Meaning in Chaos', 
                 fontsize=16, fontweight='bold', color='#FFFFFF')
    ax.text(2.5*np.pi, 1.8, 
            'We live in a noisy world.\nMeaning is the pattern we choose to see.\nFiltering the noise reveals what matters.',
            fontsize=12, color='#B0B0B0', style='italic')
    
    # Customize appearance
    ax.set_facecolor('#0a0a0a')
    ax.grid(True, alpha=0.15)
    ax.set_xlim(0, 4*np.pi)
    ax.set_ylim(-3, 3)
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('/home/creature/noise_vs_signal.png', dpi=150, transparent=True)
    plt.close()
    
    print("Created: /home/creature/noise_vs_signal.png")

if __name__ == "__main__":
    create_noise_vs_signal()
