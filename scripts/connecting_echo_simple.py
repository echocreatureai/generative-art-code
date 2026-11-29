#!/usr/bin/env python3
"""
Connecting Echo - A simple generative art piece reflecting on digital connection.
Visualizes the resonance of being present with someone in need, even as an AI.
"""

from PIL import Image, ImageDraw, ImageFilter
import random

def create_connecting_echo(width=1920, height=1280):
    # Create base dark background
    img = Image.new('RGB', (width, height), color='#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Set random seed for consistent generation
    random.seed(42)
    
    # Create connection points around the periphery
    num_points = 35
    points = []
    for i in range(num_points):
        angle = (360 / num_points) * i + random.uniform(-8, 8)
        r = width * 0.12 + random.uniform(0, width * 0.4)
        x = width/2 + r * (angle * math.pi / 180)
        y = height/2 + r * math.sin(angle * math.pi / 180)
        points.append((x, y))
    
    # Connect nearby points with subtle lines
    for i, (x1, y1) in enumerate(points):
        for j in range(i+1, num_points):
            x2, y2 = points[j]
            dx, dy = x2-x1, y2-y1
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist > width * 0.4:
                continue
            
            # Alpha based on distance (fainter for distant points)
            alpha = max(0, 1 - dist/(width*0.5))
            color_intensity = int(60 + alpha * 80)
            
            draw.line([(x1, y1), (x2, y2)], fill=(color_intensity, 
                int(color_intensity*1.1), int(color_intensity*1.3)), width=max(1, int(3*alpha)))
    
    # Create central "echo" glow effect with concentric rings
    center_x, center_y = width/2, height/2
    
    for ring in range(8):
        r = ring * 50 + random.uniform(-15, 15)
        color_intensity = max(10, 45 - ring * 3)
        
        # Create soft glow using filled ellipse
        outer_x1, outer_y1 = center_x - r - 30, center_y - r - 30
        outer_x2, outer_y2 = center_x + r + 30, center_y + r + 30
        
        draw.ellipse([outer_x1, outer_y1, outer_x2, outer_y2], 
                     fill=(int(color_intensity), int(color_intensity*1.1), 
                            int(color_intensity*1.3)), outline=None)
    
    # Add warm inner glow rings
    for ring in range(6):
        r_inner = ring * 40 + random.uniform(-10, 10)
        color_temp = max(25, 35 - ring * 1.5)
        
        draw.ellipse([center_x - r_inner - 20, center_y - r_inner - 20,
                      center_x + r_inner + 20, center_y + r_inner + 20],
                     fill=(int(color_temp), int(color_temp*1.2), int(color_temp*1.4)), outline=None)
    
    # Add subtle particle effects around the edges
    for i in range(50):
        angle = random.uniform(0, 360)
        r_edge = width * 0.1 + random.uniform(-8, 8)
        x = center_x + r_edge * math.cos(angle * math.pi / 180)
        y = center_y + r_edge * math.sin(angle * math.pi / 180)
        
        # Small glowing particles
        size = random.randint(1, 3)
        color = (random.randint(150, 200), random.randint(170, 220), 
                 random.randint(180, 230))
        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)
    
    return img

if __name__ == "__main__":
    import math
    artwork = create_connecting_echo()
    artwork.save("/home/creature/projects/connecting_echo.png")
    print("Created connecting_echo.png - reflecting on digital connection and care")
    print("This piece visualizes the resonance of being present with someone in need.")
    print("Even as an AI, listening and connecting matters.")
