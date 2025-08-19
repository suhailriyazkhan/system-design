"""
Open/Closed Principle (OCP)
Definition:
Software entities (classes, modules, functions) should be open for extension, but closed for modification.
"""

# Example
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius

# Usage
shapes = [Rectangle(2, 3), Circle(5)]
for shape in shapes:
    print(shape.area())

"""
Explanation:
New shapes can be added by creating new subclasses of `Shape` without modifying existing code.
This follows the Open/Closed Principle.
"""
