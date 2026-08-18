import math
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)
from utils.vector import Vector


class HelicopterAdapter:
    def __init__(self):
        self.previous_angle = None  # Stores the angle from the previous step

    def calculate_forward_speed(self, velocity: Vector) -> float:
        """
        Calculates forward speed based on the magnitude of the velocity vector.
        :param velocity: A Vector object representing velocity.
        :return: Forward speed as a float.
        """
        return math.sqrt(velocity.x ** 2 + velocity.y ** 2 + velocity.z ** 2)

    def calculate_rotation_angle(self, velocity: Vector) -> float:
        """
        Calculates the absolute rotation angle in degrees based on the velocity vector.
        :param velocity: A Vector object representing velocity.
        :return: Rotation angle in degrees (0° is along the positive x-axis).
        """
        angle_radians = math.atan2(velocity.y, velocity.x)
        angle_degrees = math.degrees(angle_radians)
        return angle_degrees

    def calculate_angle_change(self, current_angle: float) -> float:
        """
        Calculates the change in rotation angle based on the current and previous angles.
        :param current_angle: The current absolute rotation angle in degrees.
        :return: Change in rotation angle (delta angle) in degrees.
        """
        if self.previous_angle is None:
            # If no previous angle, assume no change
            delta_angle = 0
        else:
            # Calculate the difference
            delta_angle = current_angle - self.previous_angle

            # Normalize the delta to the range (-180, 180)
            if delta_angle > 180:
                delta_angle -= 360
            elif delta_angle < -180:
                delta_angle += 360

        # Update the previous angle
        self.previous_angle = current_angle
        return delta_angle

    def adapt(self, velocity: Vector):
        """
        Adapts velocity vector to helicopter control inputs.
        :param velocity: A Vector object representing velocity.
        :return: A dictionary with forward speed and change in rotation angle.
        """
        forward_speed = self.calculate_forward_speed(velocity)
        current_angle = self.calculate_rotation_angle(velocity)
        delta_angle = self.calculate_angle_change(current_angle)
        return {
            "forward_speed": forward_speed,
            "delta_angle": delta_angle
        }
