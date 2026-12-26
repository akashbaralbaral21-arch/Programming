# Objective: Create a parent and a child.

# Tools: Python 3 and any editor or terminal

# Create Vehicle with a brand attribute and honk().
# Create Car(Vehicle) containing only pass.
# Make a Car; call honk() and read brand.
# Repeat with Person(name, age) and Student(Person).
# Expected result: Car and Student objects use parent code with nothing written in the child.

class Vehicle:
    def __init__(self, brand):
        self.brand=brand
    def honk(self):
        print(f"this is a vechicle of brand {self.brand}")
    
class Car(Vehicle):
    pass
c=Car("toyota")
c.honk()

# Repeat with Person(name, age) and Student(Person).
class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def display(self):
        print(f"The name is {self.name} and the age is {self.age}")

class Student(Person):
    pass

S=Student("Aakash", 20)
S.display()