class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5

    def is_square(self):
        return self.width == self.height

    def resize(self, width, height):
        self.width = width
        self.height = height

    def rotate(self, angle):
        if angle == 90 or angle == 270:
            self.width, self.height = self.height, self.width

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

class RectangleFactory:
    @staticmethod
    def create_rectangle(width, height):
        return Rectangle(width, height)

class RectangleRepository:
    def __init__(self):
        self.rectangles = []

    def add_rectangle(self, rectangle):
        self.rectangles.append(rectangle)

    def remove_rectangle(self, rectangle):
        self.rectangles.remove(rectangle)

    def get_rectangles(self):
        return self.rectangles

def main():
    repository = RectangleRepository()
    rectangle1 = RectangleFactory.create_rectangle(10, 20)
    rectangle2 = RectangleFactory.create_rectangle(30, 40)
    repository.add_rectangle(rectangle1)
    repository.add_rectangle(rectangle2)
    for rectangle in repository.get_rectangles():
        print(rectangle)
        print(f"Area: {rectangle.area()}")
        print(f"Perimeter: {rectangle.perimeter()}")
        print(f"Diagonal: {rectangle.diagonal()}")
        print(f"Is square: {rectangle.is_square()}")
        rectangle.rotate(90)
        print(f"Width after rotation: {rectangle.width}")
        print(f"Height after rotation: {rectangle.height}")

if __name__ == "__main__":
    main()