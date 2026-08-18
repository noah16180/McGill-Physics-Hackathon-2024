import pygame
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from utils.body import Body
from utils.vector import Vector, vectorAdd, scalarMultiply
from utils.gravity import gravity

pygame.init()

# screen
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mcgill Physics Hackathon 2024")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (200, 200, 200)

# Constants
ffwd = 3600 * 24  # 1 hour  = 1 frame per second
scale = 1e9  # 1 pixel = 1 billion meters

# solar system
p1 = Body(3e29, 2440e3, Vector(100e9, 50e9, 0),
          Vector(-15e3, 3e3, 0), Vector(0, 0, 0))
p2 = Body(3e29, 6051e3, Vector(-100e9, -50e9, 0),
          Vector(5e3, 5e3, 0), Vector(0, 0, 0))
p3 = Body(3e29, 6051e3, Vector(50e9, -100e9, 0),
          Vector(5e3, -5e3, 0), Vector(0, 0, 0))

bodies = [p1, p2, p3]


def draw_body(screen, body, color, scale, width, height):
    x = int(width / 2 + body.position.x / scale)
    y = int(height / 2 - body.position.y / scale)
    radius = max(3, int(body.radius / scale))
    pygame.draw.circle(screen, color, (x, y), radius)


# Simulation loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # refreshes screen and adds new planet positions
    screen.fill(BLACK)
    for i in range(len(bodies)):
        current = bodies[i]
        for j in range(len(bodies)):
            if i != j:
                actor = bodies[j]
                force = gravity(current, actor)
                acc = Vector(force.x / current.mass, force.y /
                             current.mass, force.z / current.mass)
                current.acceleration = vectorAdd(current.acceleration, acc)

        # Update velocity and position
        current.velocity = vectorAdd(
            current.velocity, scalarMultiply(ffwd, current.acceleration))
        current.position = vectorAdd(
            current.position, scalarMultiply(ffwd, current.velocity))
        # Reset acceleration for the next iteration
        current.acceleration = Vector(0, 0, 0)

        # Draw the body
        color = WHITE
        draw_body(screen, current, color, scale, WIDTH, HEIGHT)

    # Update display
    pygame.display.flip()
    clock.tick(60)  # Limit to 60 frames per second

# Quit Pygame
pygame.quit()
