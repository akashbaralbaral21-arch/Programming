# Objective: Try all three levels from outside.

# Tools: Python 3 and any editor or terminal

# Create Person with public name, protected _email, private __password.
# Print each from outside the class.
# Add verify_password(guess) returning True or False without revealing the password.
# Expected result: name and _email print; __password raises AttributeError; verify returns True or False.


class Person:
    def __init__(self, name, email, password):
        self.name = name
        self._email = email
        self.__password = password

    def verify_password(self, guess):
        if guess == self.__password:
            return True
        else:
            return False


p = Person("Aakash", "Aakkk@gmail.com", "123aakash")

# Accessing attributes from outside
print(p.name)
print(p._email)

# This will raise AttributeError
# print(p.__password)

# Verifying password
print(p.verify_password("123aakash"))
print(p.verify_password("wrong123"))

    
    