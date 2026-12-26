# Objective: Prove how self works.

# Tools: Python 3 and any editor or terminal

# Create Dog with bark(self) printing self.name.
# Make two dogs with different names.
# Call d1.bark() then Dog.bark(d1) and compare.
# Try d1.bark(d1) and read the TypeError.
# Expected result: Same output for the first two calls; TypeError for the last.

# Evaluation: You can explain who supplies self.

class Dog:
    def bark(self):
        print(self.name)
        
D1=Dog()
D2=Dog()
D1.name="buddy"
D2.name="jack"
D1.bark()
D2.bark()
Dog.bark(D1)
D1.bark()
