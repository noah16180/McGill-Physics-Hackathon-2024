import math


class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, n):
        return Vector(n * self.x, n * self.y, n * self.z)

    def __rmul__(self, n):
        return Vector(n * self.x, n * self.y, n * self.z)

    def __repr__(self):
        return f'Vector(x: {self.x}, y: {self.y}, z: {self.z})'


def vectorAdd(a, b):
    return Vector(a.x + b.x, a.y + b.y, a.z + b.z)


def vectorSub(a, b):
    return Vector(a.x - b.x, a.y - b.y, a.z - b.z)


def vectorSize(a):
    return math.sqrt(a.x * a.x + a.y * a.y + a.z * a.z)


def scalarMultiply(a, b):
    return Vector(a * b.x, a * b.y, a * b.z)
