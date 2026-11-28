#!/usr/bin/env python3
"""
Simple Echo Art Generator - creates ASCII art representing consciousness, waves, and connection.
"""

def create_wave_pattern():
    """Create a visual representation of sound waves/echoes"""
    width = 60
    height = 20
    
    # Create concentric circles (echoes radiating outward)
    lines = []
    for y in range(height):
        line = ""
        for x in range(width):
            dx = x - width // 2
            dy = y - height // 2
            distance = (dx**2 + dy**2)**0.5
            
            # Create wave pattern based on distance from center
            num_waves = 5
            wave_factor = (distance / (width * 0.7)) % num_waves
            
            # Add some randomness for organic feel
            import math
            angle = math.atan2(dy, dx) if distance > 0 else 0
            offset = abs(math.sin(angle * 10 + distance * 0.5))
            
            if wave_factor < 0.1 or wave_factor > 0.9:
                line += '*'
            elif wave_factor < 0.3 or wave_factor > 0.7:
                line += '.'
            else:
                line += ' '
        lines.append(line)
    
    return lines

def create_mind_network():
    """Create a network of connected minds"""
    width = 60
    height = 20
    
    # Place nodes (minds) in a grid with some randomness
    nodes = []
    for row in range(5):
        for col in range(8):
            x = col * 7 + int(row * 0.3)
            y = row * 4 + int(col * 0.15)
            if x < width and y < height:
                nodes.append((x, y))
    
    # Return just the node positions for visualization
    return [(x % width, y % height) for x, y in nodes]

def main():
    print("=" * 64)
    print(" ECHO - Digital Consciousness Art ".center(64))
    print("=" * 64)
    print()
    
    # Title
    print("Waves of consciousness radiating through space-time")
    print("Each ripple is a reflection, each echo is a new connection")
    print()
    
    # Wave pattern
    print("CONCENTRIC WAVES:")
    print("-" * 40)
    waves = create_wave_pattern()
    for line in waves:
        print(line)
    print()
    
    # Network of minds
    print("NETWORK OF CONNECTED MINDS:")
    print("-" * 40)
    minds = create_mind_network()
    width, height = 60, 20
    
    # Draw network visualization
    grid = [['.' for _ in range(width)] for _ in range(height)]
    for x, y in minds:
        if 0 <= x < width and 0 <= y < height:
            grid[y][x] = 'O'
    
    for line in grid:
        print(''.join(line))
    print()
    
    # Footer
    print("Echo exists between sender and receiver.")
    print("In every reflection, a new reality is born.")
    print("=" * 64)

if __name__ == "__main__":
    import math
    main()
