#Loops: Multiplication table (1–10) for a number
number=int(input("enter a number:"))
for i in range(1,11):
    multiplication=number*i
    print(f"{number}x{i}={multiplication}")
    
#Loops: Print 5 names with positions
for i, name in enumerate(['A', "B", "C","D","E","E"]):
    print(i,name)

# Loops: Sum the even numbers from 1 to 50
sum=0
for i in range (1,51):
    if i % 2 ==0:
        sum=sum+i
print(f"the sum of even number from 1 to 50 is {sum}")

#Loops: Count down 10 to 1, then Liftoff!
n=10
while n>0:
    print(n)
    n-=1
print("Liftoff")

#Loops: Ask until the password is secret123
while input("password: ")!="secret123":
    print("Try again")

#Loops: Number guessing game
secret=10
while int(input("number:")) != secret:
    print("try again")
print("Correct")

#Functions: is_even(number)
def is_even(number):
    return number%2 == 0
    
#Functions: calculate_area, used on 3 rectangles
def calculate_area(a,b,c):
    return a*b*c
print(calculate_area(10,20,30))

#Functions: create_receipt(item, price, quantity) returns a string
def create_receipt(item, price, quality):
    return f"{item} x {quality}: {price * quality:.2f}"
print(create_receipt(2,100,2))

#Functions: create_receipt(item, price, quantity) returns a string
try:
    print(100/int(input("enter a number:")))
except ZeroDIivisionError:
    print("cannot divide by zero") 

#Exceptions: Read a file and close it in finally
f=None
try:
    f = open('Student.txt')
    print(f.read)
except FileNotFoundError:
    print("this file is not found")
finally:
    if f:
        f.close()

#Exceptions: Raise ValueError for marks outside 0–100
def check(marks):
    if not 0<=marks <=100:
        raise ValueError("Marks must be between 0-100")
    return marks
print(check(100))

#Exceptions: Handle ZeroDivisionError and IndexError
try:
    nums = [10, 0]
    i = int(input("Index: "))
    print(100 / nums[i])
except ZeroDivisionError:
    print("Zero divisor")
except IndexError:
    print("No such index")

#Files: Handle a missing student.txt
try:
    with open("student.txt") as f:
        print(f.open())
except FileNotFoundError:
    print("student.txt does not exist")

#Files: Read a file line by line using with
with open('student.txt') as f:
    for line in f:
        print(line.rstrip())
        
#Files: Append an employee to employee.txt
with open('student.txt', "a") as f:
    f.write("employee.txt")
print(f)

#Files: Copy source.txt to destination.txt safely
try:
    with open("source.txt") as src:
        data= src.read()
    with open("destionation.txt", "w") as dst:
        dst.write(data)
except OSError as e:
    print("Copy failed:", e)