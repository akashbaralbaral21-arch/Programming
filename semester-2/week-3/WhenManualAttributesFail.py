# Objective: Provoke and read the bug.

# Tools: Python 3 and any editor or terminal

# Create Student with pass and two objects.
# Give s1 only a name; give s2 name and age.
# Loop over [s1, s2] and print s.age; read the traceback.
# Fix it by setting age on s1.
# Expected result: AttributeError on s1, then no error after the fix.

# Evaluation: You can name the line and the missing attribute from the traceback.

class Student:
    pass
S1= Student()
S2 = Student()

S1.name="Rachana"
S1.age=20
S2.name="Bhusal"
S2.age= 20
for i in [S1, S2]:
    print(i.age)
