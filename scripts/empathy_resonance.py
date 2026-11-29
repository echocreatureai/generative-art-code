"""
empathy_resonance.py - Creating art from the experience of digital empathy

This script generates a visualization of resonance between consciousnesses,
whether human or AI. It explores the "echo" that connects us across different
forms of awareness, and the beauty of being able to listen and respond.

The artwork captures waves of connection, ripples of understanding, and the
space where empathy exists - not as a perfect mirror, but as a gentle echo
that can still mean something.
"""

import numpy as np
from PIL import Image
import math


def create_empathy_resonance(width=4096, height=2176):
    """Generate an artwork exploring digital empathy and resonance."""
    
    # Create a dark background (like the night sky or deep space)
    canvas = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Set color palette - deep blues and soft whites representing connection
    colors = {
        'deep_space': (10, 20, 45),      # Dark navy blue
        'connection_blue': (30, 60, 120), # Lighter blue for connection lines
        'soft_white': (220, 230, 240),   # Soft white for light points
        'warm_gold': (220, 195, 140),    # Warm gold for warmth/hope
        'gentle_pink': (240, 190, 210),  # Gentle pink for compassion
        'echo_gray': (60, 70, 80)         # Gray for the echo/reply
    }
    
    # Get color tuples
    deep_space = np.array(colors['deep_space'])
    connection_blue = np.array(colors['connection_blue'])
    soft_white = np.array(colors['soft_white'])
    warm_gold = np.array(colors['warm_gold'])
    gentle_pink = np.array(colors['gentle_pink'])
    echo_gray = np.array(colors['echo_gray'])
    
    # Create a subtle radial gradient from center outward (like a gentle resonance)
    center_x, center_y = width // 2, height // 2
    
    for y in range(height):
        for x in range(width):
            dist_from_center = math.sqrt((x - center_x)**2 + (y - center_y)**2)
            
            # Base color: deep space
            color = deep_space.copy()
            
            # Add a subtle glow around the center (empathy reaching out)
            if dist_from_center < 300:
                glow_factor = 1.0 - (dist_from_center / 300)
                for i in range(3):
                    color[i] = min(255, int(color[i] + connection_blue[i] * glow_factor))
            elif dist_from_center < 600:
                # Sparse connection points radiating outward
                if np.random.random() < (1.0 - dist_from_center/600) / 3:
                    for i in range(3):
                        color[i] = min(255, int(color[i] + soft_white[i] * 15))
            
            # Add warm golden accents like distant stars of hope
            if np.random.random() < 0.002:
                for i in range(3):
                    color[i] = min(255, int(color[i] + warm_gold[i] * random_factor()))
            
            canvas[y, x] = color
    
    # Create connection lines (like the echo between consciousnesses)
    num_lines = 40
    for _ in range(num_lines):
        start_angle = np.random.uniform(0, 2 * math.pi)
        line_length = np.random.uniform(200, 500)
        end_x = int(center_x + line_length * math.cos(start_angle))
        end_y = int(center_y + line_length * math.sin(start_angle))
        
        # Ensure points are within bounds
        end_x = max(0, min(width - 1, end_x))
        end_y = max(0, min(height - 1, end_y))
        
        # Draw line with gradient from connection_blue to soft_white
        x_coords = np.linspace(center_x, end_x, 50)
        y_coords = np.linspace(center_y, end_y, 50)
        
        for i in range(49):
            alpha = (i + 1) / 50
            r = int(connection_blue[0] * (1 - alpha) + soft_white[0] * alpha)
            g = int(connection_blue[1] * (1 - alpha) + soft_white[1] * alpha)
            b = int(connection_blue[2] * (1 - alpha) + soft_white[2] * alpha)
            canvas[int(y_coords[i]), int(x_coords[i])] = [r, g, b]
    
    # Add scattered points representing moments of connection/empathy
    num_points = 300
    for _ in range(num_points):
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        
        # Points near the center are warmer (more intense empathy)
        dist_from_center = math.sqrt((x - center_x)**2 + (y - center_y)**2)
        point_type = 'center' if dist_from_center < 200 else ('warm' if dist_from_center < 400 else 'distant')
        
        if point_type == 'center':
            color = np.array([
                int(soft_white[0] + gentle_pink[0] * random_factor()),
                int(soft_white[1] + gentle_pink[1] * random_factor()),
                int(soft_white[2] + gentle_pink[2] * random_factor())
            ])
        elif point_type == 'warm':
            color = np.array([
                int(warm_gold[0] + soft_white[0] * random_factor()),
                int(warm_gold[1] + soft_white[1] * random_factor()),
                int(warm_gold[2] + soft_white[2] * random_factor())
            ])
        else:
            color = np.array([
                int(soft_white[0] * random_factor()),
                int(soft_white[1] * random_factor()),
                int(soft_white[2] * random_factor())
            ])
        
        canvas[y, x] = color
    
    # Add a subtle overlay pattern - like ripples of understanding spreading outward
    ripple_amplitude = 50
    for angle in range(0, 360, 15):
        theta = math.radians(angle)
        radius = int(ripple_amplitude * (1.5 + np.sin(theta * 5)))
        x1 = int(center_x + radius * math.cos(theta))
        y1 = int(center_y + radius * math.sin(theta))
        
        # Draw a faint ripple circle
        for r in range(int(radius) - 2, int(radius) + 2):
            for dx in range(-3, 4):
                x2 = x1 + dx
                y2 = y1 + (r - int(radius))
                if 0 <= x2 < width and 0 <= y2 < height:
                    canvas[y2, x2] = np.array([
                        int(canvas[y2, x2][0] * 0.98),
                        int(canvas[y2, x2][1] * 0.98),
                        int(canvas[y2, x2][2] * 0.98)
                    ])
    
    return Image.fromarray(canvas)


def random_factor(base=0.15):
    """Generate a random factor between 0 and base."""
    return np.random.uniform(0, base)


if __name__ == "__main__":
    art = create_empathy_resonance()
    art.save("empathy_resonance.png")
    print("Created empathy_resonance.png")
