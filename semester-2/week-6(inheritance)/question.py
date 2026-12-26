# Question:

# A company wants to develop an Employee Management System using Python Object-Oriented Programming.

# Create a base class named Employee with the following attributes:
# - name
# - emp_id
# - salary
# Add a method get_info() that returns the employee's basic information.

# Now, create the following child classes:

# 1. Manager(Employee)
# - Add a department attribute.
# - Create an empty team list.
# - Add an add_to_team() method to add employees to the team.
# - Override get_info() using super() to include the department and team size.
# 2. Developer(Employee)
# - Add a language attribute.
# - Override get_info() using super() to include the programming language.
# 3. Intern(Employee)
# - Add a university attribute.
# - Override get_info() using super() to include the university name.
# Requirements
# 1. Use super().__init__() in every child class constructor.
# 2. Use super().get_info() when overriding the get_info() method.
# 3. Create at least two Developer objects, one Manager object, and one Intern object.
# 4. Add the two developers to the Manager's team.
# 5. Store all employees in a single list named staff.
# 6. Use a single loop to call get_info() for every employee.

class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def get_info(self):
        return f"The name is {self.name}, ID: {self.emp_id}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department
        self.team = []

    def add_to_team(self, employee):
        self.team.append(employee)

    def get_info(self):
        base = super().get_info()
        return f"{base}, Department: {self.department}, Team: {len(self.team)}"


class Developer(Employee):
    def __init__(self, name, emp_id, salary, language):
        super().__init__(name, emp_id, salary)
        self.language = language

    def get_info(self):
        return super().get_info() + f", Language: {self.language}"


class Intern(Employee):
    def __init__(self, name, emp_id, salary, university):
        super().__init__(name, emp_id, salary)
        self.university = university

    def get_info(self):
        return super().get_info() + f", University: {self.university}"


# Creating objects
D1 = Developer("Aakash", 101, 100000, "Python")
D2 = Developer("Safal", 102, 10000, "Java")
M = Manager("Abishak", 1, 100000, "Engineering")
I = Intern("Yubraj", 108, 100, "Softwarica")

# Adding developers to manager's team
M.add_to_team(D1)
M.add_to_team(D2)

# Creating staff list
staff = [D1, D2, M, I]

# Printing information
for i in staff:
    print(i.get_info())