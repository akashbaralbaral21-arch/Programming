# Objective: Prove how name mangling works.

# Tools: Python 3 and any editor or terminal

# Create SecretVault with a private __code.
# Try vault.__code and read the error.
# Print vault.__dict__ and use the mangled name once.
# Assign vault.__code = 0 and check the real code.
# Expected result: AttributeError; the dict shows _SecretVault__code; the real code is unchanged after the assignment.

class SecretVault:
    def __init__(self, code):
        self.__code = code

    def display(self):
        print(self.__code)


S = SecretVault(10010)

# 1. Try accessing the private attribute
# print(S.__code)  # AttributeError

# 2. Check the object's dictionary
print(S.__dict__)

# 3. Access using the mangled name
print(S._SecretVault__code)

# 4. Create a new public attribute
S.__code = 0

# 5. Display the actual private code
S.display()

# 6. Check the dictionary again
print(S.__dict__)
