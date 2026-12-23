# Objective: Trace and run the lesson 1 class.

# Tools: Python 3 and any editor or terminal

# Predict the output of the code in this topic.
# Run it and compare.
# Remove self. from one assignment in __init__, run again and explain the error.
# Expected result: Two student lines then False; AttributeError after the edit.

# Evaluation: Your prediction matched, or you can explain the difference.

class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def display(self):
        print(f"{self.name}, Age: {self.age}, Grade: {self.grade}")
s1 = Student("Abishek", 20, "A")
s1.display()