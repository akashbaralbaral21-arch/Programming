# Objective: Feel how fragile separated data and functions are.

# Tools: Python 3 and any editor or terminal

# Make three student dicts and a display_student function.
# Rename the key "grade" to "mark" in one dict only.
# Run it and read the error.
# Expected result: KeyError: 'grade' for the changed student.

# Evaluation: You can explain why the function and the data are coupled.

dict1={"name": "Alice", "age": 20, "grade": "A"}
dict2={"name":"Bob", "age": 21, "grade": "B"}
dict3={"name":"Charlie", "age": 22, "mark": "C"}
def display_student(student):
    print(f"Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
display_student(dict3)

#here due to one dict changed the other dict are affacted and the function is not able to handle the changed key, resulting in a key error.
