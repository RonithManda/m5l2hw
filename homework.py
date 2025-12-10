import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * (self.radius ** 2)
    def calculate_perimeter(self):
        return 2 * math.pi * self.radius

try:
    user_radius = float(input("Enter the radius of the circle: "))
    circle = Circle(user_radius)
    a =circle.calculate_area()
    result =circle.calculate_perimeter()
    print("The area of the circle:",a)
    print("The perimeter of the circle:",result)

except ValueError:
    print("Invalid input. Please enter a numerical value for the radius.")