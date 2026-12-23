"""Podstawowe działania na kwaternionach używane do obrotów 3D."""


import math


class Quaternion:
    def __init__(self, a=1, b=0, c=0, d=0):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)

    def __mul__(self, other):
        if not isinstance(other, Quaternion):
            return NotImplemented

        return Quaternion(
            self.a * other.a - self.b * other.b - self.c * other.c - self.d * other.d,
            self.a * other.b + self.b * other.a + self.c * other.d - self.d * other.c,
            self.a * other.c - self.b * other.d + self.c * other.a + self.d * other.b,
            self.a * other.d + self.b * other.c - self.c * other.b + self.d * other.a
        )

    def conjugate(self):
        return Quaternion(self.a, -self.b, -self.c, -self.d)

    def norm(self):
        return math.sqrt(
            self.a * self.a + self.b * self.b
            + self.c * self.c + self.d * self.d
        )

    def normalize(self):
        length = self.norm()
        if length == 0:
            raise ZeroDivisionError("Nie można normalizować zerowego kwaternionu.")

        return Quaternion(
            self.a / length,
            self.b / length,
            self.c / length,
            self.d / length
        )
