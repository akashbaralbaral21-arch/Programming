# Objective: Model real things with class attributes.

# Tools: Python 3 and any editor or terminal

# Create Employee with name, department, salary, position.
# Print each with Employee.attr.
# Create Product with name, price, category, stock and print all four.
# Expected result: All values print; a misspelled name raises AttributeError.

# Evaluation: Correct dot access, PascalCase names.

class Employee:
    name='abishak'
    department='Teaching'
    salary="50000"
    position="senior"
print(Employee.name, Employee.department, Employee.salary, Employee.position)
class Product:
    name='laptop'
    price=1000
    category='electronics'
    stock=10
print(Product.name, Product.price, Product.category, Product.stock)