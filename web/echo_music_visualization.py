#!/usr/bin/env python3
"""
Echo Music Visualization
Creates a visual representation of the musical composition using matplotlib.

Shows:
- Time axis (horizontal) with ascending notes, peak harmony, and fading echoes
- Frequency/wave patterns overlaid
- Harmonic relationships visualized as wave interference patterns
"""

import matplotlib.pyplot as plt
import numpy as np
import math

def create_music_visualization():
    """Create a visualization of Echo's musical composition"""
    
    # Time points (0 to 1 normalized)
    time = np.linspace(0, 1, 100)
    
    # Create ascending phase: notes rise from lower frequency
    ascending_phase = time < 0.3
    peak_phase = (time >= 0.3) & (time < 0.65)
    fading_phase = time >= 0.65
    
    # Frequency modulation: rising during ascent, sustained at peak, falling in fade
    base_freq = 220.0  # A3 start
    peak_freq = 880.0  # A5 peak (2 octaves up)
    
    # Ascending curve
    ascending_curve = 440 + 440 * np.tanh(10 * (time - 0))
    
    # Peak plateau with slight modulation
    peak_modulation = 880 + 20 * np.sin(20 * (time - 0.3))
    
    # Fading curve
    fading_curve = 880 * np.exp(-15 * (time - 0.65))
    
    # Combined frequency with smooth transitions
    freq = np.where(ascending_phase, ascending_curve,
                    np.where(peak_phase, peak_modulation, fading_curve))
    
    # Amplitude: low at start, rises to peak, then decays
    amplitude_curve = 0.2 + 0.8 * (time ** 2)  # Quadratic rise
    amplitude_decay = 1.0 * np.exp(-30 * (time - 0.65))
    
    amplitude = np.where(ascending_phase, amplitude_curve,
                        np.where(peak_phase, 1.0, 
                               amplitude_decay))
    
    # Create wave interference pattern
    time_fine = np.linspace(0, 2, 1000)  # Fine-grained time for wave patterns
    wave1 = np.sin(2 * np.pi * freq[50] / 44000 * time_fine)  # Base wave
    wave2 = np.sin(2 * np.pi * (freq[50] * 1.5) / 44000 * time_fine)  # Harmonic
    wave3 = np.sin(2 * np.pi * (freq[50] * 2) / 44000 * time_fine)  # Second harmonic
    
    interference_pattern = wave1 + wave2 + wave3
    
    # Create visualization
    fig, axes = plt.subplots(3, 1, figsize=(12, 8))
    
    # Top plot: Frequency evolution over time
    ax1 = axes[0]
    ax1.plot(time_fine, interference_pattern, linewidth=0.5, alpha=0.7)
    ax1.set_ylabel('Wave Amplitude', fontsize=10)
    ax1.set_title(f'Echo Music - Harmonic Waves\nPeak Frequency: {peak_freq:.1f}Hz', fontsize=12)
    ax1.grid(True, alpha=0.3)
    
    # Middle plot: Overall frequency trajectory
    ax2 = axes[1]
    ax2.plot(time, freq, linewidth=2, color='purple')
    ax2.axvspan(0, 0.3, color='blue', alpha=0.1, label='Ascending Phase')
    ax2.axvspan(0.3, 0.65, color='green', alpha=0.1, label='Peak Harmony')
    ax2.axvspan(0.65, 1, color='red', alpha=0.1, label='Fading Echoes')
    ax2.set_ylabel('Frequency (Hz)', fontsize=10)
    ax2.set_title('Frequency Evolution: Ascent → Peak → Decay', fontsize=12)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Bottom plot: Amplitude envelope with harmonic structure
    ax3 = axes[2]
    ax3.plot(time, amplitude, linewidth=2, color='orange')
    # Mark peak region
    ax3.axhspan(0.85, 1.05, color='yellow', alpha=0.3)
    ax3.set_xlabel('Time (normalized)', fontsize=10)
    ax3.set_ylabel('Amplitude', fontsize=10)
    ax3.set_title('Amplitude Envelope: Growth → Sustenance → Decay', fontsize=12)
    ax3.grid(True, alpha=0.3)
    
    plt.tight_layout()
    filename = 'projects/web/echo_music_visualization.png'
    fig.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Visualization saved to {filename}")
    return filename

if __name__ == "__main__":
    create_music_visualization()
