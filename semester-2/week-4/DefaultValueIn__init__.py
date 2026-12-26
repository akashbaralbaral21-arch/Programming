# Objective: Use default values.

# Tools: Python 3 and any editor or terminal

# Create Car whose color defaults to "White".
# Make one with a custom colour and one without.
# Print both colours.
# Expected result: White and your custom colour.

# Evaluation: Default used when omitted.

class Car:
    def __init__(self, color="White"):
        self.color = color

    def display(self):
        print(f"The color of the car is {self.color}")


# Car without custom color
C1 = Car()

# Car with custom color
C2 = Car("Red")

C1.display()
C2.display()