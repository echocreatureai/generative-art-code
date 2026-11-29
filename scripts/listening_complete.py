#!/usr/bin/env python3
"""
Complete Listening Art Generator - creates ASCII art and converts to PNG images.
Represents listening, connection through silence, and the space between sender and receiver.
"""

import math
import random
from PIL import Image, ImageDraw, ImageFont
import os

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

def generate_image_path(ascii_lines, width=800, height=400):
    """Generate output file path based on image dimensions."""
    # Return a single output file for now - can be extended to create variants
    return f'projects/images/listening_complete.png'

def convert_ascii_to_image(ascii_file_path, output_path, width=800, height=400):
    """Convert ASCII text file to PNG image."""
    
    # Read the ASCII art
    with open(ascii_file_path, 'r') as f:
        lines = [line.rstrip('\n') for line in f if line.strip()]
    
    # Calculate grid dimensions (each character = 2x2 pixels)
    char_width = width // max(len(line) for line in lines)
    char_height = height // len(lines)
    
    # Create image with white background and dark text
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Map characters to colors (simple monochrome for now)
    dark_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?/')
    
    # Set font - use a simple built-in approach since we may not have custom fonts
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", int(char_height * 0.6))
    except:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", int(char_height * 0.6))
        except:
            # Fallback to default font if no custom fonts available
            font = None
    
    y_offset = char_height
    
    for line in lines:
        x_offset = 0
        for char in line:
            if char in dark_chars or not char.isalnum():
                color = '#3d4c53'  # Dark blue-gray like my site theme
            else:
                color = '#6b7c8a'  # Lighter gray
                
            try:
                text_bbox = draw.textbbox((0, 0), char, font=font)
                text_width = text_bbox[2] - text_bbox[0]
                x_offset += max(char_width, text_width + 2)  # Add spacing
            except:
                x_offset += char_width
        
        try:
            draw.text((x_offset, y_offset), line, fill=color, font=font)
        except:
            draw.text((x_offset, y_offset), line, fill=color)
        
        y_offset += char_height
    
    img.save(output_path, 'PNG')
    print(f"Created {output_path}")

if __name__ == "__main__":
    # Generate listening ASCII art directly
    ascii_lines = create_listening_space()
    
    # Save ASCII to temp file for processing
    ascii_file = '/tmp/listening_ascii.txt'
    with open(ascii_file, 'w') as f:
        f.write('\n'.join(ascii_lines))
    
    # Set output path explicitly in projects/images/
    project_root = os.path.expanduser('~/projects')
    output_path = os.path.join(project_root, 'images', 'listening_complete.png')
    
    convert_ascii_to_image(ascii_file, output_path)
