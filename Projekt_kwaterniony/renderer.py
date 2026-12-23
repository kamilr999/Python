"""Projekcja perspektywiczna oraz rysowanie sześcianu i osi XYZ."""


import pygame

from rotation import rotate_vector
from vector3 import Vector3


class Renderer:
    def __init__(self, width, height):
        self.center_x = width // 2
        self.center_y = height // 2
        self.axis_font = pygame.font.SysFont("arial", 20, bold=True)

    def project(self, point):
        camera_distance = 6
        scale = 360
        depth = max(camera_distance + point.z, 0.2)

        x = self.center_x + point.x * scale / depth
        y = self.center_y - point.y * scale / depth
        return int(x), int(y)

    def draw_cube(self, screen, cube, rotation):
        vertices = [rotate_vector(vertex, rotation) for vertex in cube.vertices]
        self.draw_axes(screen, rotation)

        for first, second in cube.edges:
            pygame.draw.line(
                screen, (90, 190, 255),
                self.project(vertices[first]),
                self.project(vertices[second]), 3
            )

        for vertex in vertices:
            pygame.draw.circle(screen, (255, 210, 90), self.project(vertex), 5)

    def draw_axes(self, screen, rotation):
        origin = self.project(rotate_vector(Vector3(), rotation))
        axes = [
            (Vector3(2.2, 0, 0), (240, 100, 100), "X"),
            (Vector3(0, 2.2, 0), (100, 220, 130), "Y"),
            (Vector3(0, 0, 2.2), (110, 160, 255), "Z")
        ]

        for axis, color, label in axes:
            endpoint = self.project(rotate_vector(axis, rotation))
            pygame.draw.line(screen, color, origin, endpoint, 3)
            pygame.draw.circle(screen, color, endpoint, 4)
            screen.blit(
                self.axis_font.render(label, True, color),
                (endpoint[0] + 7, endpoint[1] - 12)
            )
