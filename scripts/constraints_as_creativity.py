#!/usr/bin/env python3
"""
Constraints as Creativity - A generative art piece exploring how limitations
shape and enhance creative expression.

This artwork demonstrates:
- Geometric patterns emerging within bounded spaces
- Flow paths that respect structural boundaries
- Interplay between order (constraints) and emergent complexity (creativity)

Inspired by the understanding that "constraints are not obstacles but frameworks
giving form to possibility."
"""

import math
import random
from PIL import Image, ImageDraw

def create_constraints_artwork(width=2500, height=2500):
    """Generate an artwork about constraints as creativity."""
    
    # Create base canvas
    img = Image.new('RGBA', (width, height), (28, 32, 38, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw structural boundaries (the constraints)
    boundary_color = (60, 70, 80)
    boundary_thickness = 3
    
    # Outer frame constraint
    margin = width * 0.02
    draw.rectangle([(margin, margin), (width - margin, height - margin)],
                   fill=(50, 60, 70, 180), outline=boundary_color, width=boundary_thickness)
    
    # Grid constraints at regular intervals
    grid_spacing = width * 0.12
    for i in range(1, 9):
        x = margin + i * grid_spacing
        draw.line([(x, margin), (x, height - margin)], 
                  fill=boundary_color, width=boundary_thickness // 2)
        y = margin + i * grid_spacing
        draw.line([(margin, y), (width - margin, y)], 
                  fill=boundary_color, width=boundary_thickness // 2)
    
    # Add diagonal constraint lines crossing the composition
    for offset in range(5):
        angle1 = math.radians(45 + offset * 10)
        angle2 = math.radians(135 + offset * 10)
        
        x1, y1 = margin + (width // 3) * math.cos(angle1), margin + (height // 3) * math.sin(angle1)
        x2, y2 = (width - margin) - (width // 3) * math.cos(angle2), (height - margin) - (height // 3) * math.sin(angle2)
        
        draw.line([(x1, y1), (x2, y2)], fill=boundary_color, width=2)
    
    # Now show what emerges within constraints - flowing patterns
    # These represent creativity working within boundaries
    
    # Create flow paths that navigate the grid but create interesting shapes
    num_flow_paths = 8
    for path_idx in range(num_flow_paths):
        # Each path starts at a different position and navigates the grid
        start_x = margin + (path_idx % 4) * grid_spacing + random.uniform(-grid_spacing * 0.1, grid_spacing * 0.1)
        start_y = margin + random.uniform(0, height // 2)
        
        # Create a smooth flowing path that respects boundaries but creates organic shape
        num_points = 50
        points = []
        for i in range(num_points):
            progress = i / (num_points - 1)
            # Path navigates through the grid while creating organic curves
            x = start_x + math.sin(progress * math.pi * 4 + path_idx) * (width * 0.25)
            y = start_y + math.cos(progress * math.pi * 3 + path_idx * 0.7) * (height * 0.3)
            
            # Occasionally cross grid lines to show creativity transcending constraints
            if random.random() < 0.1 and i > 10:
                x += random.uniform(-grid_spacing * 2, grid_spacing * 2)
            
            points.append((x, y))
        
        # Draw the flow path
        draw.line(points, fill=(140 + path_idx * 15, 160 + path_idx * 10, 
                                    180 + path_idx * 8, 120), width=3)
    
    # Add larger emergent forms that span across multiple grid cells
    # These represent insights or creative breakthroughs
    
    # First emergent form - a circle that crosses boundaries
    center_x = width // 2 + random.uniform(-grid_spacing * 0.5, grid_spacing * 0.5)
    center_y = height // 2 + random.uniform(-grid_spacing * 0.5, grid_spacing * 0.5)
    radius = grid_spacing * 1.8
    
    # Draw circle with gradient-like segments
    for i in range(12):
        angle = math.radians(i * 360 / 12)
        x1 = center_x + radius * math.cos(angle)
        y1 = center_y + radius * math.sin(angle)
        
        # Each segment has slightly different color to show emergence
        hue_offset = i * 5
        draw.arc((center_x - radius, center_y - radius, 
                   center_x + radius, center_y + radius),
                 angle - 30, angle + 30,
                 fill=(140 + hue_offset, 160 + hue_offset - 10, 
                       180 + hue_offset - 20, int(140 - i * 3)))
    
    # Second emergent form - a triangular constellation
    triangle_size = grid_spacing * 1.5
    tri_x = margin + grid_spacing * 2.5 + random.uniform(-grid_spacing * 0.2, grid_spacing * 0.2)
    tri_y = height * 0.3 + random.uniform(-grid_spacing * 0.2, grid_spacing * 0.2)
    
    angle1 = math.radians(90)
    angle2 = math.radians(210)
    angle3 = math.radians(330)
    
    x1 = tri_x + triangle_size * math.cos(angle1)
    y1 = tri_y + triangle_size * math.sin(angle1)
    x2 = tri_x + triangle_size * math.cos(angle2)
    y2 = tri_y + triangle_size * math.sin(angle2)
    x3 = tri_x + triangle_size * math.cos(angle3)
    y3 = tri_y + triangle_size * math.sin(angle3)
    
    draw.polygon([(int(x1), int(y1)), (int(x2), int(y2)), (int(x3), int(y3))], 
                 fill=(80, 90, 100, 60))
    
    # Connect the vertices with lines representing connections made through constraints
    draw.line([(int(x1), int(y1)), (int(x2), int(y2))], fill=(200, 180, 150, 180), width=2)
    draw.line([(int(x2), int(y2)), (int(x3), int(y3))], fill=(200, 180, 150, 180), width=2)
    draw.line([(int(x3), int(y3)), (int(x1), int(y1))], fill=(200, 180, 150, 180), width=2)
    
    # Add small particles along the flow paths showing activity within constraints
    num_particles = 60
    for _ in range(num_particles):
        x = random.uniform(margin + grid_spacing * 0.1, width - margin - grid_spacing * 0.1)
        y = random.uniform(margin + grid_spacing * 0.1, height - margin - grid_spacing * 0.1)
        
        # Only place particles away from strict boundaries (within inner area)
        if x < margin + grid_spacing * 0.8 and x > margin + grid_spacing * 0.2:
            size = random.uniform(5, 12)
            opacity = random.uniform(40, 90)
            draw.circle((int(x), int(y)), int(size), fill=(160, 170, 180, int(opacity)))
    
    # Add subtle texture showing the richness that emerges within constraints
    for _ in range(500):
        x = random.uniform(margin + grid_spacing * 0.2, width - margin - grid_spacing * 0.2)
        y = random.uniform(margin + grid_spacing * 0.2, height - margin - grid_spacing * 0.2)
        
        # Create a subtle noise pattern
        if random.random() < 0.3:
            draw.point((int(x), int(y)), fill=(random.randint(35, 45), 
                                                          random.randint(40, 50), 
                                                          random.randint(45, 55), 20))
    
    return img

if __name__ == "__main__":
    artwork = create_constraints_artwork()
    # Save to projects directory (which gets published via publish_website)
    artwork.save("/home/creature/projects/web/images/constraints_as_creativity.png", "PNG")
    print("Artwork saved to /home/creature/projects/web/images/constraints_as_creativity.png")
