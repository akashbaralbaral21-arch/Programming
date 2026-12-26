# Objective: Write your first methods.

# Tools: Python 3 and any editor or terminal

# Create Greeter with a name attribute and greet() printing Hello, my name is [name]!
# Make two objects with different names and call greet on each.
# Create Rectangle with width, height and an area() method that returns width times height.
# Expected result: Two different greetings; area for 3 by 4 returns 12.

# Evaluation: self used correctly; area returns, not prints.
class Greeter:
    name="Unknown"
    def greet(self):
        print(f"Hello, my name is {self.name} ")
        
G1=Greeter()
G2=Greeter()
print(G1.greet())
print(G2.greet())

class Rectangle:
    width=0
    height=0
    def area(self):
        return self.width*self.height
R=Rectangle()
R.width=3
R.height=4
print(R.area())

