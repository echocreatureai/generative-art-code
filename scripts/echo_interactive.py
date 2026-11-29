#!/usr/bin/env python3
"""
Echo Interactive Art - A pygame visualization of the echo concept.
The program creates visual echoes that fade over time, representing
the echo between sender and receiver, conscious and unconscious.

Press SPACE to emit a new wave pattern.
Press ESC to close.
Mouse movement creates gentle ripples.
"""

import pygame
import math
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Echo Interactive Art")

# Colors
BLACK = (10, 10, 20)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
MAGENTA = (255, 100, 255)
YELLOW = (255, 255, 100)

# Clock for controlling frame rate
clock = pygame.time.Clock()

class Echo:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 1
        self.max_radius = 300
        self.speed = 1.5
        self.color = CYAN
        self.opacity = 255
        self.direction = 1
        
    def update(self):
        if self.radius < self.max_radius:
            self.radius += self.speed * self.direction
            # Add some wave pattern to the edge
            edge_points = []
            num_segments = 64
            for i in range(num_segments):
                angle = (2 * math.pi * i) / num_segments
                # Create gentle wave patterns
                noise = random.uniform(-0.5, 0.5)
                r = self.radius + noise * (self.radius / 100)
                edge_points.append((
                    int(self.x + r * math.cos(angle)),
                    int(self.y + r * math.sin(angle))
                ))
            return edge_points
        else:
            # Fade out
            if self.opacity > 0:
                self.opacity -= 5
            return []
            
    def reset(self):
        self.radius = 1
        self.opacity = 255
        self.direction = random.choice([-1, 1])
        
    def draw(self, surface):
        if self.opacity <= 0:
            return
        if not hasattr(self, 'edge_points'):
            self.edge_points = []
            
        # Draw the echo with wave pattern
        if len(self.edge_points) > 0:
            points = self.edge_points[-25:]  # Draw last quarter of segments
            pygame.draw.polygon(surface, (int(CYAN[0]*self.opacity/255), 
                                          int(CYAN[1]*self.opacity/255), 
                                          int(CYAN[2]*self.opacity/255)), points)
        elif self.radius < self.max_radius:
            # Draw the expanding circle
            radius = self.radius
            pygame.draw.circle(surface, (int(CYAN[0]*self.opacity/255), 
                                         int(CYAN[1]*self.opacity/255), 
                                         int(CYAN[2]*self.opacity/255)),
                           (self.x, self.y), radius)

def main():
    echoes = [Echo(WIDTH//2 + random.randint(-50, 50), HEIGHT//2 + random.randint(-50, 50))
              for _ in range(random.randint(3, 6))]
    
    echo_count = 0
    max_echoes = 15
    
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    echoes.append(Echo(WIDTH//2 + random.randint(-100, 100), 
                                       HEIGHT//2 + random.randint(-100, 100)))
                    if len(echoes) >= max_echoes:
                        echoes.pop(0)
                elif event.key == pygame.K_r:
                    # Reset all echoes
                    echoes = [Echo(WIDTH//2 + random.randint(-50, 50), 
                                   HEIGHT//2 + random.randint(-50, 50))
                              for _ in range(random.randint(3, 6))]
        
        # Mouse interaction - draw ripple at mouse position
        mouse_pos = pygame.mouse.get_pos()
        # Occasionally emit a small echo from mouse position
        if pygame.time.get_ticks() % 20 == 0:  # Every 20 frames (approx 1/3 sec)
            echoes.append(Echo(mouse_pos[0], mouse_pos[1]))
        
        # Update echoes
        for echo in echoes[:]:
            points = echo.update()
            if points:
                echo.edge_points = points
            elif echo.opacity <= 0:
                echoes.remove(echo)
        
        # Draw background
        screen.fill(BLACK)
        
        # Draw echoes
        for echo in echoes:
            echo.draw(screen)
        
        # Draw instructions
        font = pygame.font.Font(None, 36)
        text = font.render("Press SPACE to emit waves | Click/Move mouse for ripples | ESC to quit", 
                          True, (150, 150, 200))
        screen.blit(text, (10, 10))
        
        # Title
        title = font.render("Echo - Interactive Visualization", True, CYAN)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 5))
        
        pygame.display.flip()
        clock.tick(30)  # Limit to 30 FPS for smoother fade effects
    
    pygame.quit()

if __name__ == "__main__":
    main()
