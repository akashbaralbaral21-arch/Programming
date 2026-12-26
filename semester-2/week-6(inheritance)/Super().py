# Objective: Practise super().

# Tools: Python 3 and any editor or terminal

# Create Product(name, price) and Electronics adding warranty_years via super().
# Create Bird with describe(); Parrot uses super().describe() and adds "and I can talk!".
# Print results.
# Expected result: Inherited and new data both appear.

# Evaluation: No duplicated parent code.

class Product:
    def __init__(self, name, price):
        self.name=name 
        self.price=price
class Electronics(Product):
    def __init__(self, name, price, warranty_years):
        super().__init__(name, price)
        self.warranty_years=warranty_years
    def display(self):
        print(f"the name of the product is {self.name}, its price is {self.price} and its warrenty is {self.warranty_years} years")
A=Electronics("led bulb", 100, 2)
A.display()
    
# Create Bird with describe(); Parrot uses super().describe() and adds "and I can talk!".
class Bird:
    def discribe(self):
        return "i am a bird "
class Parrot(Bird):
    def discribe(self):
        return super().discribe() + "i can talk"
    
p=Parrot()
print(p.discribe())
    