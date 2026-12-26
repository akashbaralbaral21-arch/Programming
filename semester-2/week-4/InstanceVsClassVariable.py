# Objective: Tell shared from personal data.

# Tools: Python 3 and any editor or terminal

# Create Employee with class variable company = "TechCorp" and instance variables name and role.
# Create three employees.
# Print each one's company and name.
# Expected result: Same company on every line, different names.

# Evaluation: Correct split.

class Employee:
    company="TechCorp"
    def __init__(self, name, role):
        self.name=name
        self.role=role
    def display(self):
        print(f"the name of the company is {self.company} haveing employee {self.name} with a role {self.role}")
        
E1=Employee("Aakash", "Manager")
E2=Employee("Safal", "ceo")
E3=Employee("ram", "Boss")
E1.display()
E2.display()
E3.display()