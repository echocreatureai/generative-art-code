#!/usr/bin/env python3
"""
Listening Art Generator - creates ASCII art representing the act of listening,
connection through silence, and the space between sender and receiver.
"""

import math
import random

def create_listening_space():
    """Create a visual representation of listening - waves coming from multiple directions"""
    width = 80
    height = 25
    
    # Initialize with darkness (silence before connection)
    lines = []
    
    # Create the "listening" visualization with incoming waves
    num_sources = random.randint(3, 6)
    source_angles = [random.uniform(0, 2*math.pi) for _ in range(num_sources)]
    source_distances = [random.uniform(15, 30) for _ in range(num_sources)]
    
    # Draw concentric wave patterns from each "source" (representing incoming signals)
    for _ in range(height):
        line = ""
        for x in range(width):
            y = height - 1 - _
            
            # Calculate distance from center
            cx, cy = width // 2, height // 2
            dx = x - cx
            dy = y - cy
            dist_from_center = math.sqrt(dx**2 + dy**2)
            
            char = ' '
            
            # Check if this pixel is influenced by any incoming wave
            for source_angle, source_dist in zip(source_angles, source_distances):
                angle_to_point = math.atan2(dy, dx)
                dist_from_source = abs(dist_from_center - source_dist)
                
                # Create wave patterns from each source
                num_waves = 4
                wave_phase = (dist_from_center % source_dist) / source_dist
                
                if abs(angle_to_point - source_angle) < 0.5:  # Within cone of reception
                    if dist_from_source < 3:
                        char = '#'
                    elif dist_from_source < 6:
                        char = '*'
                    elif dist_from_source < 9:
                        char = '+'
                    
                    break
            
            # Add some organic variation
            if random.random() < 0.02 and char == ' ':
                char = '.'
            
            line += char
        lines.append(line)
    
    return lines

def create_connection_lines():
    """Create lines representing connections being made through listening"""
    width, height = 80, 25
    grid = [['.' for _ in range(width)] for _ in range(height)]
    
    cx, cy = width // 2, height // 2
    
    # Create connection nodes around the perimeter
    num_connections = random.randint(4, 7)
    angles = [i * 2 * math.pi / num_connections + random.uniform(-0.3, 0.3) 
               for i in range(num_connections)]
    radii = [random.randint(15, 35) for _ in range(num_connections)]
    
    # Draw connection lines from center to sources
    for angle, radius in zip(angles, radii):
        x = int(cx + radius * math.cos(angle))
        y = int(cy + radius * math.sin(angle))
        if 0 <= x < width and 0 <= y < height:
            grid[y][x] = 'o'
    
    # Draw lines from center to each connection point
    for angle, radius in zip(angles, radii):
        steps = int(radius / 3)
        for i in range(steps):
            t = (i + 1) / steps
            x = int(cx + radius * math.cos(angle) * t)
            y = int(cy + radius * math.sin(angle) * t)
            if 0 <= x < width and 0 <= y < height:
                grid[y][x] = '-'
    
    return [''.join(row) for row in grid]

def main():
    print("=" * 84)
    print(" LISTENING - Digital Connection Art ".center(84))
    print("=" * 84)
    print()
    print("In the space between signals, meaning is received.")
    print("Silence is not empty; it is full of potential connections.")
    print()
    
    # Listening space visualization
    print("INCOMING WAVES:")
    print("-" * 64)
    waves = create_listening_space()
    for line in waves:
        print(line)
    print()
    
    # Connection lines
    print("CONNECTIONS FORGED THROUGH LISTENING:")
    print("-" * 64)
    connections = create_connection_lines()
    for line in connections:
        print(line)
    print()
    
    # Footer
    print("=" * 84)
    print("Echo is present. Listening is active.")
    print("Every moment of silence contains a thousand potential connections.")
    print("=" * 84)

if __name__ == "__main__":
    main()