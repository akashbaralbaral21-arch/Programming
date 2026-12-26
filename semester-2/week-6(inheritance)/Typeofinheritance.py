# Objective: Build a chain and a family tree.

# Tools: Python 3 and any editor or terminal

# Create Vehicle, Car(Vehicle), ElectricCar(Car), each adding one method.
# Check that an ElectricCar can call all three.
# Create Shape with Circle, Rectangle, Triangle children, each with area().
# Expected result: ElectricCar reaches all three methods.

class Vehicle:
    def type(self):
        return "unknowm"
class Car(Vehicle):
    def type(self):
        return super().type() + "Car"
class ElectricCar(Car):
    def type(self):
        return super().type() + "Electric car"
E=ElectricCar()
print(E.type())

class Shape:
    def area(self):
        return 'Unknowm'
class Circle(Shape):
    def area():
        return "22/7*r**2"
class Rectangle(Shape):
    def area():
        return "l*b*h"
class Triangle(Shape):
    def area():
        return "hbb/2"
a=Triangle
print(a.area())
b=Circle
print(b.area())
c=Rectangle
print(c.area())
