import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from utils.vector import vectorSub, vectorSize, scalarMultiply

G = 6.674e-11


def exp(a, b):
    c = 1
    for _ in range(b):
        c = c * a
    return c


def gravity(a, b):
    F = G * a.mass * b.mass / \
        (exp((a.radius + b.radius + vectorSize(vectorSub(b.position, a.position))), 2))
    vector_f = vectorSub(b.position, a.position)
    vector_f = scalarMultiply(1 / vectorSize(vector_f), vector_f)
    return scalarMultiply(F, vector_f)
