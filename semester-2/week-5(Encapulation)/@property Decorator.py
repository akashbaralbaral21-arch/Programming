# Objective: Build validated properties.

# Tools: Python 3 and any editor or terminal

# Create Employee with a read-only employee_id property and a settable salary property accepting positive values only.
# Create Rectangle with width and height setters (positive only) and a read-only area property.
# Test each rule, including error cases.
# Expected result: salary rejects 0 or negatives with ValueError; employee_id cannot be set; area follows width.


class Employee:
    def __init__(self, employee_id, salary):
        self.__employee_id = employee_id
        self.salary = salary

    @property
    def emp_id(self):
        return self.__employee_id

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            raise ValueError("Salary must be positive.")


E = Employee(1010, 100000)

print(E.emp_id)
print(E.salary)

E.salary = 120000
print(E.salary)

# E.emp_id = 2020  # AttributeError
# E.salary = 0     # ValueError


# Create Rectangle with width and height setters (positive only) and a read-only area property.


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, value):
        if value > 0:
            self.__width = value
        else:
            raise ValueError("Width must be positive")

    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        if value > 0:
            self.__height = value
        else:
            raise ValueError("Height must be positive")

    @property
    def area(self):
        return self.__width * self.__height


R = Rectangle(10, 20)

print(R.width)
print(R.height)
print(R.area)

R.width = 30
print(R.area)

# R.width = 0  # Raises ValueError
