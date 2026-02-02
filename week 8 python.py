# Base class
class Square:
    def __init__(self, side):
        self.side = side
        print("Square constructor called")

    def getPeri(self):
        return 4 * self.side

    def getArea(self):
        return self.side * self.side

    def __del__(self):
        print("Square destructor called")


# Derived class
class Cube(Square):
    def __init__(self, side):
        super().__init__(side)
        print("Cube constructor called")

    # Surface area of cube
    def getArea(self):
        return 6 * self.side * self.side

    # Volume of cube
    def getVolume(self):
        return self.side ** 3

    def __del__(self):
        print("Cube destructor called")


# application of class
c = Cube(5)

print("Perimeter of square base:", c.getPeri())
print("Area of square base:", super(Cube, c).getArea())
print("Surface area of cube:", c.getArea())
print("Volume of cube:", c.getVolume())
