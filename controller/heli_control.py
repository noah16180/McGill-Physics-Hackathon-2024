import pygame
import math
import serial

import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from utils.body import Body
from utils.vector import Vector, vectorAdd, vectorSub, vectorSize, scalarMultiply
from utils.gravity import gravity
import controller.heli_control as heli_control

arduino = serial.Serial('COM5', 19200)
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
RED = (255, 0, 0)

# Constants
ffwd = 3600 * 24  # 1 hour  = 1 frame per second
planet_size_scale = 5
scale = 1e9  # 1 pixel = 1 billion meters
angle_min = 10
pos_min = 10
ratio = 3e-11
heli_angle = 0
update_time = 20
arrow_length_scale = 100  # Scaling factor for the arrow length

# solar system
earth = Body(5.97e24, 6371e3, Vector(148e9, 0, 0),
             Vector(0, 3e4, 0), Vector(0, 0, 0))
sun = Body(1.989e30, 696e6, Vector(0, 0, 0), Vector(0, 0, 0), Vector(0, 0, 0))

helipos = Vector(earth.position.x * ratio, 0, 0)

bodies = [earth, sun]


def draw_body(screen, body, color, scale, width, height):
    x = int(width / 2 + body.position.x / scale)
    y = int(height / 2 - body.position.y / scale)
    radius = max(3, int(body.radius / scale)) * planet_size_scale
    pygame.draw.circle(screen, color, (x, y), radius)


def draw_velocity_arrow(screen, body, color, scale, width, height):
    start_x = int(width / 2 + body.position.x / scale)
    start_y = int(height / 2 - body.position.y / scale)
    vel_x = body.velocity.x * arrow_length_scale / scale
    vel_y = -body.velocity.y * arrow_length_scale / \
        scale  # Invert Y for screen coordinates
    end_x = start_x + int(vel_x)
    end_y = start_y + int(vel_y)

    # Draw the line
    pygame.draw.line(screen, color, (start_x, start_y), (end_x, end_y), 2)

    # Draw the arrowhead
    angle = math.atan2(-vel_y, vel_x)  # Calculate the angle of the arrow
    arrow_size = 10  # Size of the arrowhead
    arrow_points = [
        (end_x, end_y),
        (end_x - arrow_size * math.cos(angle - math.pi / 6),
         end_y - arrow_size * math.sin(angle - math.pi / 6)),
        (end_x - arrow_size * math.cos(angle + math.pi / 6),
         end_y - arrow_size * math.sin(angle + math.pi / 6)),
    ]
    pygame.draw.polygon(screen, color, arrow_points)


# Simulation loop
running = True
clock = pygame.time.Clock()

m = 0
posi = Vector(0, 0, 0)
angi = 0
while running:
    m += 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Refreshes screen and adds new planet positions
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

        # Draw the velocity arrow
        draw_velocity_arrow(screen, current, RED, scale, WIDTH, HEIGHT)

    if m % update_time == 1:
        helipos = scalarMultiply(ratio, earth.position)
        heli_angle = 180 * math.atan(helipos.y / helipos.x) / math.pi
        if heli_angle < 0:
            heli_angle += 180
        if helipos.y < 0:
            heli_angle += 180

        poschange = 100 * vectorSize(vectorSub(helipos, posi))  # (in cm)
        anglechange = round(heli_angle - angi)
    if anglechange >= angle_min:
        print(anglechange)
        arduino.write(b'a')
        angi = heli_angle
        anglechange = 0
    if poschange >= pos_min:
        print(poschange)
        arduino.write(b'w')
        posi = helipos
        poschange = 0
    # Update display
    pygame.display.flip()
    clock.tick(10)  # Limit to 60 frames per second

# Quit Pygame
pygame.quit()
arduino.close()
