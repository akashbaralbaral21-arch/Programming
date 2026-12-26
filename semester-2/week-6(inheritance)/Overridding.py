# Objective: Extend a parent's method.

# Tools: Python 3 and any editor or terminal

# Create Person with greet() returning "Hello".
# Create FormalPerson that calls super().greet() and adds "Pleased to meet you."
# Print the result.
# Expected result: Hello. Pleased to meet you.

class Person:
    def greet(self):
        return "Hello"


class FormalPerson(Person):
    def greet(self):
        message = super().greet()
        return message + ". Pleased to meet you."


s = FormalPerson()
print(s.greet())