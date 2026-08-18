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

# Constants
ffwd = 3600 * 24  # 1 hour  = 1 frame per second
planet_size_scale = 5
scale = 1e9  # 1 pixel = 1 billion meters
angle_min = 10
pos_min = 10
ratio = 3e-11
heli_angle = 0
update_time = 20

# solar system
earth = Body(5.97e24, 6371e3, Vector(148e9, 0, 0),
             Vector(0, 3e4, 0), Vector(0, 0, 0))
sun = Body(1.989e30, 696e6, Vector(0, 0, 0), Vector(0, 0, 0), Vector(0, 0, 0))

helipos = Vector(earth.position.x*ratio, 0, 0)

bodies = [earth, sun]


def draw_body(screen, body, color, scale, width, height):
    x = int(width / 2 + body.position.x / scale)
    y = int(height / 2 - body.position.y / scale)
    radius = max(3, int(body.radius / scale))*planet_size_scale
    pygame.draw.circle(screen, color, (x, y), radius)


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

    if m % update_time == 1:
        # posi = helipos
        # angi = heli_angle
        helipos = scalarMultiply(ratio, earth.position)
        heli_angle = 180*math.atan(helipos.y/helipos.x)/math.pi
        if heli_angle < 0:
            heli_angle += 180
        if helipos.y < 0:
            heli_angle += 180

        poschange = 100*vectorSize(vectorSub(helipos, posi))  # (in cm)
        anglechange = round(heli_angle - angi)
    if anglechange >= angle_min:
        print(anglechange)
        arduino.write(b'a')
        # heli_control.send_angle_change_to_arduino(anglechange)
        angi = heli_angle
        anglechange = 0
    if poschange >= pos_min:
        print(poschange)
       # heli_control.send_position_change_to_arduino(poschange)
        arduino.write(b'w')
        posi = helipos
        poschange = 0
    # Update display
    pygame.display.flip()
    clock.tick(10)  # Limit to 60 frames per second


# Quit Pygame
pygame.quit()
arduino.close()
