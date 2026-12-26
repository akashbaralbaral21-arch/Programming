# Objective: Specialise a parent.

# Tools: Python 3 and any editor or terminal

# Create Person with name and age; create Teacher(Person) adding subject and a teach() method.
# Create Shape with color; create Circle adding radius and area().
# Print the teacher's name and the circle's color and area.
# Expected result: Inherited and new attributes both work.

# Evaluation: super().__init__ used in both children.

class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name,age)
        self.subject=subject
    def teach(self):
        print(f"The name is {self.name}, his age is {self.age} and teaches {self.subject}")
        
T=Teacher("Abishak", 25, "Professional Python Programming")
T.teach()

class Shape:
    def __init__(self, color):
        self.color=color
        
class Circle(Shape):
    def __init__(self,color, radius):
        super().__init__(color)
        self.radius=radius
    def area(self):
        print(f"The color of the circle is {self.color} and its area is {22/7*((self.radius)**2)}")
C=Circle("red", 2)
C.area()

        