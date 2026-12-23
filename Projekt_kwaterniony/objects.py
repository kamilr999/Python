"""Definicja wierzchołków i krawędzi sześcianu."""


from vector3 import Vector3


class Cube:
    def __init__(self, size=2):
        half = size / 2
        self.vertices = [
            Vector3(-half, -half, -half),
            Vector3( half, -half, -half),
            Vector3( half,  half, -half),
            Vector3(-half,  half, -half),
            Vector3(-half, -half,  half),
            Vector3( half, -half,  half),
            Vector3( half,  half,  half),
            Vector3(-half,  half,  half)
        ]

        self.edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7)
        ]
