# Objective: Set and change attributes on separate objects.

# Tools: Python 3 and any editor or terminal

# Create Pet with pass and one object.
# Set name and age, print, change age, print again.
# Create Product with two objects; give each name, price, quantity; print price times quantity for each.
# Expected result: Different age before and after; two separate totals.

# Evaluation: Dot notation only; objects stay independent.

class Pet:
    pass
P1=Pet()
P1.name="Buddy"
P1.age=10
print(P1.name, P1.age)
P1.name="Jack"
P1.age=4
print(P1.name, P1.age)