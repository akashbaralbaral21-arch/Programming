# Objective: Verify object types.

# Tools: Python 3 and any editor or terminal

# Create Phone and make two objects.
# Print type() of each.
# Test isinstance against Phone, int and str.
# Expected result: Phone True; int False; str False.

# Evaluation: Correct results and you can say why.

class Phone:
    pass
P1=Phone()
P2=Phone()
print(isinstance(P1, Phone))
print(isinstance(P1, int))
print(isinstance(P2, str))
