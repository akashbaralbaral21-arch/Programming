# Objective: Override methods.

# Tools: Python 3 and any editor or terminal

# Create Shape with info() returning "I am a shape"; Circle and Square override it.
# Create Vehicle with fuel_type() returning "Unknown"; override in ElectricCar ("Electric") and GasCar ("Gasoline").
# Loop through one of each and print the results.
# Expected result: Each object prints its own answer.

class Shape:
    def __init__(self):
        pass
    def info(self):
        print("I am a shape")
class Circle(Shape):
    def __init__(self):
        pass
    def info(self):
        print("i am a circle")
class Square(Shape):
    def __init__(self):
        pass
    def info(self):
        print("I am a square")

for i in [Shape(),Circle(),Square()]:
    i.info()
    
# Create Vehicle with fuel_type() returning "Unknown"; override in ElectricCar ("Electric") and GasCar ("Gasoline").
 
class Vehicle():
    def __init__(self):
        pass
    def fuel_type(self):
        print("Unknown")
class ElectricCar(Vehicle):
    def fuel_type(self):
        print("Electric")
class GasCar(Vehicle):
    def fuel_type(self):
        print("Gasoline")
        
for i in [Vehicle(), ElectricCar(), GasCar()]:
    i.fuel_type()