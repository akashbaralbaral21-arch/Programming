# Objective: Create and compare objects.

# Tools: Python 3 and any editor or terminal

# Define Fruit with name = "Unknown".
# Create three Fruit objects.
# Print each and check apple is banana.
# Expected result: Three different addresses; every is comparison gives False.

# Evaluation: Parentheses used; you can explain the output.

class Fruit:
    name='Unknown'
F1=Fruit
F2=Fruit
F3=Fruit
print(F1,F2,F3)
print(isinstance(F1, F2))
