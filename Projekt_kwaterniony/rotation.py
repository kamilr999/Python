"""Tworzenie kwaternionów obrotu i obracanie wektorów."""


import math

from quaternion import Quaternion
from vector3 import Vector3


def quaternion_from_axis_angle(axis, angle_degrees):
    """Tworzy kwaternion obrotu wokół osi o zadany kąt w stopniach."""
    axis_length = axis.length()
    if axis_length == 0:
        raise ValueError("Oś obrotu nie może być wektorem zerowym.")

    axis = axis / axis_length
    half_angle = math.radians(angle_degrees) / 2
    sine = math.sin(half_angle)

    return Quaternion(
        math.cos(half_angle),
        axis.x * sine,
        axis.y * sine,
        axis.z * sine
    )


def rotate_vector(vector, rotation):
    """Obraca wektor wzorem q * v * q⁻¹."""
    rotation = rotation.normalize()
    vector_quaternion = Quaternion(0, vector.x, vector.y, vector.z)
    result = rotation * vector_quaternion * rotation.conjugate()

    return Vector3(result.b, result.c, result.d)
