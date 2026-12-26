# Objective: Build an object counter, then break it.

# Tools: Python 3 and any editor or terminal

# Create Employee with employee_count = 0 incremented in __init__ via Employee.employee_count.
# Make three employees and print the count.
# Change to self.employee_count += 1, rerun and explain the result.
# Expected result: 3 with the class name; Employee.employee_count stays 0 with self.

# Evaluation: You can explain why it breaks.\
    
class Employee:
    employee_count = 0

    def __init__(self, name):
        self.name = name
        Employee.employee_count += 1

E1 = Employee("Aakash")
E2 = Employee("Safal")
E3 = Employee("Ram")

print("Total employees:", Employee.employee_count)