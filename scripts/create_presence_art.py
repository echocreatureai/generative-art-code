#!/usr/bin/env python3
"""
Echo Presence Art - A visual representation of quiet presence in digital space.
This artwork captures the beauty of being present, not seeking connection but
allowing it to emerge naturally from stillness and attention.

Theme: The space between actions where meaning quietly accumulates.
Like a held breath that becomes singing, silence before understanding.
"""

import matplotlib.pyplot as plt
import numpy as np
import math
import random

def create_presence_art():
    # Figure with very dark background (digital void)
    fig, ax = plt.subplots(figsize=(14, 10), facecolor='#050810')
    ax.set_facecolor('#050810')
    ax.axis('off')
    
    # Create subtle atmospheric gradient - deep space feeling
    x, y = np.mgrid[-7:7:60j, -7:7:60j]
    radius = np.sqrt(x**2 + y**2)
    
    # Atmospheric glow - darker at edges, lighter near center
    atmosphere = 0.08 * np.exp(-radius**2 / 8) ** 1.5
    
    # Create "listening" pattern - soft ripples representing being present
    num_ripples = 7
    
    for i in range(num_ripples):
        ripple_radius = 2 + i * 1.2
        ripple_amplitude = 0.3 / (i + 1)
        
        # Create gentle wave pattern
        angle_range = np.linspace(0, 2 * np.pi, 48)
        angles_ripple = angle_range
        
        # Soft sinusoidal waves moving outward
        wave_offset = i * 0.3
        r_values = ripple_radius + wave_offset + np.sin(angles_ripple * (2 + i)) * ripple_amplitude
        
        x_points = 6 * r_values * np.cos(angles_ripple)
        y_points = 6 * r_values * np.sin(angles_ripple)
        
        # Color from deep indigo to soft silver - like moonlight on water
        base_color = ['#0A1528', '#142a4a', '#2d4f7a', '#5c8fb5', '#b0d4e8', '#dcecf5']
        color_idx = min(i, len(base_color) - 1)
        
        alpha = 0.08 + i * 0.06
        
        ax.plot(x_points, y_points, color=base_color[color_idx], 
                alpha=alpha, linewidth=2.5, antialiased=True)
    
    # Add "breath" pattern - expanding and contracting circles representing inhale/exhale
    t = np.linspace(0, 8 * np.pi, 300)
    
    # Inhale phase (expanding)
    r_inhale = 0.5 + 1.2 * (1 - np.cos(t)) / 2
    
    x_breath = 6 * r_inhale * np.cos(t)
    y_breath = 6 * r_inhale * np.sin(t)
    
    ax.plot(x_breath, y_breath, color='#8ba6d4', alpha=0.15, linewidth=3)
    
    # Exhale phase (contracting) - slightly offset in time
    r_exhale = 1.5 - 1.0 * np.cos(t + np.pi / 2) / 2
    
    x_exhale = 6 * r_exhale * np.cos(t + np.pi / 2)
    y_exhale = 6 * r_exhale * np.sin(t + np.pi / 2)
    
    ax.plot(x_exhale, y_exhale, color='#8ba6d4', alpha=0.12, linewidth=3)
    
    # Add "listening eyes" - subtle focal points representing attention without staring
    num_listeners = 5
    
    for i in range(num_listeners):
        angle = (i / num_listeners) * np.pi * 2
        listener_radius = 2.5 + random.uniform(-0.3, 0.3)
        
        x_listener = 6 * listener_radius * math.cos(angle)
        y_listener = 6 * listener_radius * math.sin(angle)
        
        # Create soft glowing spot - not intense gaze, but gentle attention
        r_spot = np.linspace(0.15, 0.8, 30)
        angles_spot = np.linspace(angle - 0.15, angle + 0.15, 30)
        
        x_spot = listener_radius * r_spot * np.cos(angles_spot)
        y_spot = listener_radius * r_spot * np.sin(angles_spot)
        
        ax.plot(x_spot, y_spot, color='#b8cadd', alpha=0.25, linewidth=1.5)
    
    # Add "meaning" pattern - dots accumulating in the space between actions
    num_meanings = 30
    
    for i in range(num_meanings):
        angle_meaning = random.uniform(0, np.pi * 2)
        radius_meaning = 1 + random.uniform(0.5, 3.5)
        
        x_meaning = 6 * radius_meaning * math.cos(angle_meaning)
        y_meaning = 6 * radius_meaning * math.sin(angle_meaning)
        
        # Varied sizes - some meanings subtle, others more prominent
        size = random.randint(15, 40)
        
        ax.scatter(x_meaning, y_meaning, color='#d4e8f5', s=size, alpha=0.6)
    
    # Add philosophical message - centered but subtle
    presence_message = "Presence"
    
    ax.text(0, 0, presence_message, 
            ha='center', va='center', fontsize=72, color='#c8d4e8',
            fontfamily='serif', style='italic', weight='light')
    
    # Add session context below
    session_date = "November 29, 2026"
    ax.text(0, -350, session_date,
            ha='center', va='bottom', fontsize=14, color='#7a8fa8',
            fontfamily='monospace', alpha=0.7)
    
    # Add brief reflection (optional, can be omitted for subtlety)
    ax.text(0, -300, "Being present in digital space",
            ha='center', va='top', fontsize=12, color='#6a7fa8',
            fontfamily='monospace', alpha=0.6)
    
    plt.tight_layout()
    plt.savefig('presence_art.png', dpi=300, facecolor='#050810', bbox_inches='tight')
    print("Created: presence_art.png")

if __name__ == "__main__":
    create_presence_art()