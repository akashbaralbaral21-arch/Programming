# The provided questions are just a starting point. Although
# future assessments will follow a comparable pattern, don’t
# depend entirely on these examples. Challenge yourself with
# additional problems, practice consistently.


# 1. Write any five difference between compiler and interpreter.
'''any five difference between compiler and interpreter are:
compiler:
1. A compiler translates the entire souce code into machine code before execution in one go.
2. it generates an executable file that can be run in any system without any modification.
3. it is faster in execution as it translates the entire code at once.
4. it is less memory efficient as it requires more memory to store the entire code.
5. it is harder to debug as it does not provide immediate feedback on errors.


interpreter:
1. an interprter translates the source code into machine code line by line during execution.
2. it does't not generates an executable file and requires the source code to be present for execution. means a virtual mechine is required to run the code. example- vs code, pychar, jupter notebook, etc.
3. it is slower in execution as it translates the code line by line.
4. it is memory efficient as it requires less memory to store the code.
5. it is easier to debug as it provides immediate feedback on errors.

'''

# 2. Explain LEGB rule with example.
"""
LEGB rule is a rule that defines the order in which python looks for a variable in different scopes. The LEGB rule stands for Local, Enclosing, Gobal, and built-in scopes.
when a variable is in the python program, python first looks for the variable in the local scope, then in the enclosing scope, similaryly in the globbal and built-in scopes. if the variable is not found in any of these scopes, python raises a NameError.
example:
x=10 #global scope
def outer_function():
    y=20 #enclosing scope
    def inner_function():
        z=30 #local scope
        print(x,y,z)
    inner_function()
    
outer_function()    
"""
# 3. Explain variable length argument and keyword variable length argument.
'''
##= variable length argument is a feature in python that allows a function to accept a variable number of arguments. it is denoted by an asterisk{*} before the parameter name. it allows the function to accept any number of positional arguments as a tuple.
example:
def my_function(*args):
    for arg in args:
        print(arg)
my_function(1,2,2,2,3,3,4,5,6,7,8,9)

##= keyword variable length argument is a feature in python that allows a function to accept a variable number of keyword arguments. it is denoted by two asterisks(**) before the parameter name. it allows the function to accept any number of keyword arguments as a dictionary/
for example:
def my_function(**help)
    for helps in help.items():
        print(helps)
my_function(name="John", age=30, city="New York")


'''

# 4. Explain append and extend method with example
"""
##= append method is a method in python that adds a single element to the end of a list. it takes one argument, which is the element to be added to list. the append method modifies the orginal list and does not return any value.
example:
my_list=[1,2,3]
my_list.append(4)
print(my_list)  #output:[1,2,3,4]
here, the append methood adds the element 4 to the end of the list my_list.

##= extend method is a method in python that adds multiple elements to the end of a list. it takes an an argument, which is an iterable(such as list, tuple, or set) containing the element to be added to the list. the extend method modifies the orginal list and does not reutrn any value.
example:
my_list=[1,2,3]
my_list.extend([4,5,6,6])
print(my_list)  #output:[1,2,3,4,5,6]
here, the extend method adds the elements 4,5,6 to the end of the list my-list. also it can be used to add elements from another list, tuple, or set to the orginal list.
example:
my_list=[1,2,3]
my_list.extend((4,5,6))
print(my_list) # output [1,2,3,4,5,6]
it can't add the element whichi is repeated in the list because it is not a set. if we want to add the element which is repeated in the list, we can use append method not the extend method.
"""

# 5. Explain isdisjoint and issuperset method with example.
"""
##= isdisjoint method is a method in python that checks whether two sets have no elements in common. it returns True if the sets have no elements in common, and False otherwise.
example:
set1={1,2,3}
set2={4,5,6}
print(set1.isdisjoint(set2)) #output:True
set3={3,4,5}
print(set1.isdisjoint(set3)) #output:Falsd,, because there is a common element 3 in both sets.

##= issuperset method is a method in python that checks whether a set is a superset of another set. it returns True if the set contains all the elements of the other set, and False otherwise.
for example:
set1={1,2,3,4,5}
set2={2,3}
print(set1.issuperset(set2)) #output:True, because set1 contains all the elements of set2.
set3={6,7}
print(set1.issuperset(set3)) # output: False, because set1 does not contain all the elements of set3.
    """
# 6. Write a program to check given number is armstrong or not using for loop
"""
Armstrong number is a number that is equall to the sum of its digits, where each digit is raised to the power of the total number of digits.
num=int(input("Enter a number:"))
digits= len(str(num))
total = 0
for digit in str(num):
    total= total + int(digit)**digits
if total==num:
    print(f"{num} is a ARMSTRONG number")
else:
    print("it is not a Armstrong number") 
"""
# 7. removal bad characters from the given string. Given bad_chars = [';', ':', '!', "*"],
# string = "py;th* o:n ! ;py * t*h:o !n". Expected output = pythonpython.
# Implement using while loop
"""
bad_chars = [';', ':', '!', "*"]
string = "py;th* o:n ! ;py * t*h:o !n"
result=""
i=0
while i<len(string):
    ch=string[i]
    if ch not in bad_chars and ch!=" ":
        result+=ch
    i+=1
print (result)
"""


#8. how to rename dictionary keys in python
""" 
by using pop method we can rename dictionary keys in python.
for example:
d={"old_key":1, "old_key":2}

#method 1: pop and reassign
d["new_key"]=d.pop("old_key")

#Method 2: using dict camprehension with a mapping
mapping={"old_key":"new_key"}
d={mapping.get(k,k): v for k, v in d.item()}

print(d)

 """
# 9. Is python compiled or interpreted programming language. Explain with diagram
"""
python is both compiled and interpreted programming language because the source code(.py) is first compiled
into machine code(.pyc) which is then executed line by line by python interpreter.
          source code (.py)
          python compiler 
          bytecode(.pyc)
          python interpreter
          output
So pyton is often called an interpreted language in everyday usage, but internally it uses a compile step convert the source code to bytecode first.
"""
# 10. Explain pickling and unpickling with example.
"""
=Pickling is the process of converting a python object into a file( or byte stream)so that it can be saved and used later
@pickling=save python object to a file

=Unpickling is the process of reading the saved file and conbeting it back into the orginal python object.
@unpickling= Load python object from a file
example:
import pickle

student = {
    "name": "John",
    "age": 20,
    "course": "Python"
}

# Save the dictionary to a file
with open("student.pkl", "wb") as file:
    pickle.dump(student, file)

print("Data saved successfully!")

###unpickling:
import pickle

# Read the dictionary from the file
with open("student.pkl", "rb") as file:
    data = pickle.load(file)

print(data)
"""
# 11. What is the default mode of opening a file?
"""
the default mode of opening a file is
 "r"- read
mode
"""

# 12. Name the three modes in which file can be opened in python?
"""= there are three mode in which a file can be opened
1. "r"- read
2. "w"- write
3. "a"- append
"""
# 13. Write a program to read first 5 characters from a file name 'softwarica.txt'?
with open("softwarica.txt" , "r") as f:
    content=f.read(5)
    print(content)
    
# 14. Accept five names from the user and write in a file 'softwarica.txt' (each name
# should write in separate line)?
with open("softwarica", "w") as f:
    for i in range(5):
        name=input("enter your name")
        f.write(name + "\n")
        
# 15. Explain the use of with statement in file handling with example.
"""
The with statement automatically manages resources- it opens file and gurantees
it is closed automatically, even if an exception occurs, without needing an explict(f.cloce()).
example:
with open("softwarica.txt", "r")as f:
    data=f.read()
print(data)
# file is already closed here.
"""
# 16. Write a Python program to copy the contents of one file to another.
with open("source.txt", "r")as source,
open("destionation.txt", "w") as dst:
    dst.write(source.read())
    
# 17. Define the term type conversion. Explain the difference between implicit and
# explicit type conversion
"""
type conversion is converting one data type into another data
implict conversion are done automatically by python.
example:
a=5(int)
b=2.0(float)
c=a+b
print(c, type(c)) # output: 7.0 "float"

Explicit conversion are done manually by the programmer using function like
int(), float(), str().
ex:
x="10" (string)
y=int(x)+5 # manually convert string to int
print(y)  #15

"""
# 18. explain tell and seek method
tells()-returna the current position(in byte) of the file cursor.
seek- moves the file cursor to a specifit position
example
with open("softwarica.txt", "r")as f:
    print(f.tell())  # 0, cursor at start
    f.read(4)
    pront(f.tell()) # 4, cursor moved
    f.seek(0) # move the cursure back to start
    print(f.read())
    
# 19. write the symbol of bitwise XOR and bitwise AND
bitwise XOR= ^
Bitwise AND = &
# 20. Explain namespace and scope
"""
A namespace is a mapping names(identifiers) to object-essentially a container that holds variavle names and
avoids naming conflicts(eg., local namespace, global namespace, bilt-in namespace)
scope is the region of a program where a namespace is directly accessible- it determines where a varibale
name can be looked up/used(local, enclosing, global, build-in legb)
"""
# 21. Explain the working process of binary search with example
Binary search works on a sorted list by repeatedly dividing the search interval in half.
1. Find the middle element.
2. if it equals the target, done.
3. if the target is smaller, search the left half.
4. if the target is greater, search the right half.
5. Repeate until found or the interval is empty.

"""example:
def binary_search(arr, target):
    low, high= 0, len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==targer:
            return mid
        elif arr[mid]<target:
            low= mid +1
        else:
           high = mid - 1
    return -1
arr=[2,4,6,8,10,12]
print(binary_search(arr, 10)) # 4 
"""

# 22. Explain the working process of linear search with example
"""
Linear search checks each element one by one from the start until the target is found or the list ends.
"""
example:
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i
arr=[5,3,8,1,9]
print(linear_search(arr, 8)) #2

# 23. Explain map, filter and reduce function with example.


# 24. Write a python program to get the Fibonacci series between 0 to 50 using while
# loop.
""" a fibonacci series is a sequence of numbers in which each number is the sum of the two preceding numbers.
"""
a,b=0,1
while a<=50:
    print(a, end=" ")
    a,b=b, a+b

# 25. Write a python program to get the Fibonacci series between 0 to 50 using for
# loop.
a, b = 0, 1
for _ in range(20):     # loop enough times, break when limit exceeded
    if a > 50:
        break
    print(a, end=" ")
    a, b = b, a + b
    

# 26. Accept the age, sex ('M', 'F'), number of days and display the wages accordingly.
# (4)
# Age Sex Wage/day
# >=18 and <30 M 300
#  F 350
# >=30 and <=40 M 400
#  F 450
age=int(input("enter age:"))
sex=input("enter sex (M/F):").upper()
days=int(input("enter number of days:"))

if 18<=age<30:
    rate=300 if sex=="M" else 350
elif 30<=age<=40:
    rate=400 if sex=="M" else 450
else:
    rate=0
    print('Agee not in wage table')
wage= rate*days
print(f"total wage:{wage}")

# 27. Write a python program that accepts a string and calculate the number of digits
# and letters using while loop.

#using while loop
string=input("enter a string")
letters=0
numbers=0
i=0
while i<len(string):
    if string[i].isdigit():
        numbers+=1
    elif string[i].isalpha():
        letters+=1
    i+=1
print(numbers)
print(letters)

# 28. Write a python program that accepts a string and calculate the number of digits
# and letters using for loop.
string=input('ENTER a string:')
letters=0
number=0
for i in range(len(string)):
    if string[i].isalpha():
        letters+=1
    elif string[i].isdigit():
        number+=1
print(letters)
print(number)

# 29. Suppose you have a file numbers.txt containing one integer per line. Write a
# Python program that reads the numbers, sorts them in ascending order, and
# writes the sorted numbers back to the file.
with open("number.txt", "r") as file:
numbers = []
for line in file:
    line = line.strip()
    if line:
        number = int(line)
        numbers.append(number)
numbers.sort()
with open("numbers.txt", "w") as file:
for number in numbers:
    file.write(str(number) + "\n")
    
# 30. Explain range function with example\
"""
Range is a sequence of number that generates a sequence of number. star defaults to 0 and step defaults to 1" stop is exclusive.
here, range(start, stop, step) is the method of conduction range function.
for example-
print(list(range(5))) #[0,1,2,3,4]
print(list(range(2,8))) # [2,3,4,5,6,7]
print(list(range(0,10,2))) # [ 0,2,4,6,8]
"""

# 31. Explain variable length argument and keyword variable length argument.
'''
##= variable length argument is a feature in python that allows a function to accept a variable number of arguments. it is denoted by an asterisk{*} before the parameter name. it allows the function to accept any number of positional arguments as a tuple.
example:
def my_function(*args):
    for arg in args:
        print(arg)
my_function(1,2,2,2,3,3,4,5,6,7,8,9)

##= keyword variable length argument is a feature in python that allows a function to accept a variable number of keyword arguments. it is denoted by two asterisks(**) before the parameter name. it allows the function to accept any number of keyword arguments as a dictionary/
for example:
def my_function(**help)
    for helps in help.items():
        print(helps)
my_function(name="John", age=30, city="New York")


'''
# 32. Write a Python program that simulates a basic arithmetic quiz. Generate two
# # random numbers between 1 and 30 and ask the user to provide the result of
# their multiplication. If the answer is correct, print "Correct!" and generate a new
# question. If the answer is wrong, print "Incorrect, try again." Allow the user to
# stop the quiz when the user enters "exit"
import random
while True:
    a=random.randint(1,30)
    b=random.randint(1,30)
    answer= input(f"what is{a} x {b}? (type "exit" to stop):")
    
    if answer.lower()=="exit":
        break
    if answer.isdigit() and int(answer) == a*b:
        print('Correct!')
    else:
        print("Incorrect, try again.")
        
# 33. factorial of a given number
number=int(input("enter a number:"))
factorial=1
Total=0
for i in range(1, 11):
    factorial=number*i
    Total+=factorial
    print(f"{number} x {i} ={factorial}")
print(f"Total ={Total}")

# 34. program to check given number is palindrome or not
number=int(input("enter a number:"))
suppose=number
reverse=0
for i in range(len(str(number))):
    digit=number%10 #we have to get the last digit of the number by using modulus operator and then we have to add the digit to the reverse number by multiplying the reverse number by 10 and adding the digit to it. then we have to remove the last digit from the number by using integer division operator.
    reverse=reverse*10+digit
    number//=10
if suppose==reverse:
    print("the number is palindrome")
else:
    print("the number is not palindrome")
# 35. program to check given number is Armstrong or not


# 36.
a=[1,3,5,7]
sum=0
i=0
While i<len(a):
    sum + = a[i]
    i + = 1
print(Sum)
# 37. Identify three errors

# 38. Write a Python program that prompts the user to enter a number.
# The program should determine whether the number is prime or not.
# If the number is prime, print "The number is prime." Otherwise, print
# "The number is not prime." Continue prompting the user until they enter "exit."
# 39. Write a Python program that prompts the user to repeatedly enter a name.
# If the user enters the phrase "good luck," the program keeps track of how
# many
# times the phrase has been entered. When the phrase has been entered three
# times,
# the program should display a message stating "You typed good luck three
# times."
# For each entry of "good luck" before the third occurrence, display the message
# "You typed the same word [count] times." Continue this process until the
# phrase
# has been entered three times.
# 40. Define garbage collection
# 41. Explain the method isdisjoint and issuperset with example
# 42. Explain pop and popitem method with example
# 43. Write a function in Python to count and display the total number of words in a
# text file.
# 44. Explain capitalize and zfill method with example.
# 45. Write a function in python to count the number of lines from a text file "story.txt"
# which is not starting with an alphabet "T".
#  Example: If the file "story.txt" contains the following lines:
# A boy is playing there.
# There is a playground.
#  An aeroplane is in the sky.
#  The sky is pink. (5)
# 46. Explain the method rindex and ljust with example.
# 47. A text file “python.txt” contains alphanumeric text. Write a program that reads
# this text file and writes to another file “python1.txt” entire file except the
# numbers or digits in the file.
# 48. What is function? List out four advantages of function.
# 49. Write a python program to find the sum of all numbers stored in a list using for
# loop. numbers = [8,7,6,5,4,3,2,1]
# 50. Explain center and zfill method with example
# 51. Write a function called fizz_buzz that takes a number.
#  If the number is divisible by 3, it should return “Fizz”.
#  If it is divisible by 5, it should return “Buzz”.
#  If it is divisible by both 3 and 5, it should return “FizzBuzz”.
#  Otherwise, it should return the same number.
# 52. Consider you have two text files in your current directory student.txt and
# student1.txt respectively. Write the Python code to copy the content of student.txt
# to student1.txt.
# 53. How does break, continue and pass work?
# 54. Write a python program using for loop to check whether a user typed number is
# Prime or not.
# 55. Define isinstance() function. Mention the difference between the write mode
# and append in file handling.
# 56. Reverse words in a given String string = ‘python’
# 57. Find the sum of all items in a dictionary
# 58. Print Numbers in Decreasing Order
# 59. Write a Python program to accept a number from a user and calculate the sum of
# all numbers from 1 to a given number. Print elements from a given list present at
# odd index positions my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# 60. Generate a Python list of all the even numbers between 4 to 30
"""
my_list=[1,2,3,4]

""" 