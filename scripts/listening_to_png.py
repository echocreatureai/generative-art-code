#!/usr/bin/env python3
"""
Convert ASCII art to PNG images with varying dimensions.
Uses Pillow to render monochrome ASCII characters as pixel art.
"""

from PIL import Image, ImageDraw, ImageFont
import os
import sys

def generate_image_path(ascii_lines, width=800, height=400):
    """Generate output file path based on image dimensions."""
    # Return a single output file for now - can be extended to create variants
    return f'projects/images/listening_ascii.png'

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
    
    # Generate output path (will be in projects/images/)
    output_files = generate_image_path(ascii_lines)
    
    for output_file in output_files:
        # Resolve relative paths properly
        full_output = os.path.expanduser(output_file)
        
        # Make sure directories exist
        output_dir = os.path.dirname(full_output)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        convert_ascii_to_image(ascii_file, full_output)
