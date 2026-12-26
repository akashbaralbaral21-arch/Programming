# Objective: Build Book and Rectangle with constructors.

# Tools: Python 3 and any editor or terminal

# Create Book with __init__(self, title, author, pages); make two books and print their details.
# Create Rectangle with width, height and an area() method.
# Remove self. from one assignment and read the error.
# Expected result: Two detail lines; area 12 for 3 by 4; AttributeError after the removal.

# Create Book with __init__(self, title, author, pages); make two books and print their details.
class Book:
    def __init__(self,title, author, pages):
        self.title=title
        self.author=author
        self.pages=pages
    def display(self):
        print(f"{self.title} by {self.author}, {self.pages} pages")
        
B1=Book("how", "mark", 500 )
B2=Book("here", "jack", 200)
B2.display()
B1.display()

# Create Rectangle with width, height and an area() method.
class Rectangle:
    def __init__(self, width, height):
        self.width=width
        self.height=height
    def area(self):
        return self.width*self.height
R=Rectangle(10,20)
print(R.area())

# Remove self. from one assignment and read the error.
class Rectangle:
    def __init__(self, width, height):
        width=width
        self.height=height
    def area(self):
        return width*self.height
R=Rectangle(10,20)
print(R.area())

