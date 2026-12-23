"""Wektor z trzema współrzędnymi."""


class Vector3:
    def __init__(self, x=0, y=0, z=0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    def length(self):
        return (self.x ** 2 + self.y ** 2 + self.z ** 2) ** 0.5

    def __truediv__(self, number):
        if number == 0:
            raise ZeroDivisionError("Nie można dzielić wektora przez zero.")
        return Vector3(self.x / number, self.y / number, self.z / number)
