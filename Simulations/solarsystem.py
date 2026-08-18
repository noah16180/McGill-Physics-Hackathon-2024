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
scale = 1.5e10  # 1 pixel = 1 billion meters

# solar system
mercury = Body(3.285e23, 2440e3, Vector(58.33e9, 0, 0),
               Vector(0, 4.787e4, 0), Vector(0, 0, 0))
venus = Body(4.867e24, 6051e3, Vector(108.86e9, 0, 0),
             Vector(0, 3.5e4, 0), Vector(0, 0, 0))
earth = Body(5.97e24, 6371e3, Vector(148e9, 0, 0),
             Vector(0, 3e4, 0), Vector(0, 0, 0))
mars = Body(6.417e23, 3485e3, Vector(235e9, 0, 0),
            Vector(0, 2.4e4, 0), Vector(0, 0, 0))
jupiter = Body(19e26, 68e6, Vector(758e9, 0, 0),
               Vector(0, 1.3e4, 0), Vector(0, 0, 0))
saturn = Body(5.68e26, 57e6, Vector(1.442e12, 0, 0),
              Vector(0, 9.67e3, 0), Vector(0, 0, 0))
uranus = Body(86.8e24, 25e6, Vector(2.9e12, 0, 0),
              Vector(0, 8.3e3, 0), Vector(0, 0, 0))
neptune = Body(1.024e26, 24.5e6, Vector(4.47e12, 0, 0),
               Vector(0, 5.5e3, 0), Vector(0, 0, 0))
sun = Body(1.989e30, 696e6, Vector(0, 0, 0), Vector(0, 0, 0), Vector(0, 0, 0))

bodies = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune, sun]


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
        color = YELLOW if current == sun else BLUE
        draw_body(screen, current, color, scale, WIDTH, HEIGHT)

    # Update display
    pygame.display.flip()
    clock.tick(60)  # Limit to 60 frames per second

# Quit Pygame
pygame.quit()
