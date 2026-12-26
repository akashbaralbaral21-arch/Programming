# Objective: Try both designs.

# Tools: Python 3 and any editor or terminal

# Run the code in this topic.
# Print the MRO names for FlyingFish.
# Add a Wheel class and give Car a list of four wheels as an attribute.
# Expected result: swim, fly, a list of class names, and a car with wheels.

# Evaluation: You can say which relationship is is-a and which is has-a.

class Fish:
    def swim(self):
        print("Swimming")
class Bird:
    def fly(self):
        print("flying")
class FlyingFish(Fish, Bird):
    pass
f=FlyingFish()
f.swim()
f.fly()

print([c.__name__ for c in FlyingFish.__mro__])


class Wheel:
    def __init__(self, position):
        self.position = position


class Car:
    def __init__(self):
        self.wheels = [
            Wheel("Front left"),
            Wheel("Front right"),
            Wheel("Back left"),
            Wheel("Back right")
        ]


c = Car()

for wheel in c.wheels:
    print(wheel.position)